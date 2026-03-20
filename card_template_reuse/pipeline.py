from __future__ import annotations

import base64
import csv
import io
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

import cv2
import numpy as np
from PIL import Image
from sklearn.cluster import DBSCAN
from sklearn.metrics.pairwise import cosine_distances
from tqdm import tqdm


@dataclass
class Record:
    case_id: str
    doc_front_path: Path
    liveness_face_path: Path | None = None


class FaceMasker:
    def __init__(self) -> None:
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        self.detector = cv2.CascadeClassifier(cascade_path)

    def mask_face(self, bgr: np.ndarray) -> np.ndarray:
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        faces = self.detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(32, 32))
        out = bgr.copy()
        if len(faces) == 0:
            return out
        x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
        out[y : y + h, x : x + w] = 0
        return out


class ClipEmbedder:
    def __init__(self, model_name: str = "ViT-B-32", pretrained: str = "laion2b_s34b_b79k") -> None:
        import open_clip
        import torch

        self.torch = torch
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model, _, self.preprocess = open_clip.create_model_and_transforms(model_name, pretrained=pretrained)
        self.model.eval().to(self.device)

    def embed_bgr(self, bgr: np.ndarray) -> np.ndarray:
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(rgb)
        with self.torch.no_grad():
            x = self.preprocess(pil).unsqueeze(0).to(self.device)
            feat = self.model.encode_image(x)
            feat = feat / feat.norm(dim=-1, keepdim=True)
        return feat.detach().cpu().numpy()[0]


def parse_csv(csv_path: Path, root_dir: Path) -> List[Record]:
    rows: List[Record] = []
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        for r in reader:
            case_id = str(r.get("signature_id") or r.get("case_id") or r.get("id") or "")
            if not case_id:
                continue
            doc_front = r.get("doc_front_path") or r.get("doc_front") or r.get("document_front") or ""
            live = r.get("liveness_face_path") or r.get("liveness") or ""
            doc_path = (root_dir / doc_front).resolve() if doc_front else None
            if not doc_path or not doc_path.exists():
                continue
            live_path = (root_dir / live).resolve() if live else None
            if live_path and not live_path.exists():
                live_path = None
            rows.append(Record(case_id=case_id, doc_front_path=doc_path, liveness_face_path=live_path))
    return rows


def cluster_embeddings(embs: np.ndarray, eps: float = 0.12, min_samples: int = 2) -> np.ndarray:
    dmat = cosine_distances(embs)
    model = DBSCAN(metric="precomputed", eps=eps, min_samples=min_samples)
    return model.fit_predict(dmat)


def _thumb_base64(path: Path, max_w: int = 220) -> str:
    img = Image.open(path).convert("RGB")
    w, h = img.size
    if w > max_w:
        nh = int(h * (max_w / w))
        img = img.resize((max_w, nh))
    bio = io.BytesIO()
    img.save(bio, format="JPEG", quality=80)
    return base64.b64encode(bio.getvalue()).decode("ascii")


def write_reports(
    out_dir: Path,
    records: Iterable[Record],
    labels: np.ndarray,
    embs: np.ndarray,
) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    recs = list(records)
    csv_out = out_dir / "template_clusters.csv"
    with csv_out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["case_id", "doc_front_path", "cluster_id"])
        for rec, lb in zip(recs, labels):
            w.writerow([rec.case_id, str(rec.doc_front_path), int(lb)])

    html_out = out_dir / "template_clusters.html"
    clusters = {}
    for i, lb in enumerate(labels):
        clusters.setdefault(int(lb), []).append(i)

    lines = [
        "<html><head><meta charset='utf-8'><title>Card Template Reuse Report</title></head><body>",
        "<h1>Card Template Reuse Report</h1>",
        f"<p>Total records: {len(recs)} | clusters (excluding noise): {sum(1 for k in clusters if k >= 0)}</p>",
    ]
    for cid, idxs in sorted(clusters.items(), key=lambda x: (x[0] < 0, x[0])):
        if cid < 0:
            continue
        lines.append(f"<h2>Cluster {cid} (size={len(idxs)})</h2><table border='1' cellspacing='0' cellpadding='6'>")
        lines.append("<tr><th>case_id</th><th>doc_front</th></tr>")
        for i in idxs:
            rec = recs[i]
            b64 = _thumb_base64(rec.doc_front_path)
            lines.append(
                "<tr>"
                f"<td><code>{rec.case_id}</code></td>"
                f"<td><img src='data:image/jpeg;base64,{b64}'/></td>"
                "</tr>"
            )
        lines.append("</table>")
    lines.append("</body></html>")
    html_out.write_text("\n".join(lines), encoding="utf-8")

    np.savez(out_dir / "doc_front_face_masked_embeddings.npz", embeddings=embs, labels=labels)


def run_pipeline(csv_path: Path, image_root: Path, out_dir: Path, eps: float, min_samples: int) -> dict:
    records = parse_csv(csv_path, image_root)
    if not records:
        raise RuntimeError("No valid records with existing doc_front images found.")

    masker = FaceMasker()
    embedder = ClipEmbedder()

    feats: List[np.ndarray] = []
    kept: List[Record] = []
    for rec in tqdm(records, desc="Embedding doc_front (face-masked)"):
        bgr = cv2.imread(str(rec.doc_front_path))
        if bgr is None:
            continue
        masked = masker.mask_face(bgr)
        feat = embedder.embed_bgr(masked)
        feats.append(feat)
        kept.append(rec)

    embs = np.stack(feats, axis=0)
    labels = cluster_embeddings(embs, eps=eps, min_samples=min_samples)
    write_reports(out_dir, kept, labels, embs)

    cluster_sizes = {}
    for lb in labels:
        cluster_sizes[int(lb)] = cluster_sizes.get(int(lb), 0) + 1
    return {
        "input_records": len(records),
        "embedded_records": len(kept),
        "clusters_excluding_noise": sum(1 for k in cluster_sizes if k >= 0),
        "largest_cluster": max((v for k, v in cluster_sizes.items() if k >= 0), default=0),
        "noise_count": cluster_sizes.get(-1, 0),
        "output_dir": str(out_dir),
    }

