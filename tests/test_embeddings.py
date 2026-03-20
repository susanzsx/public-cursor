import numpy as np

from forgery_pipeline.embeddings import EmbeddingExtractor


def test_embedding_shape_and_norm():
    extractor = EmbeddingExtractor(output_dim=512)
    img = np.random.randint(0, 255, size=(32, 32, 3), dtype=np.uint8)
    emb = extractor.extract(img)
    assert emb.shape == (512,)
    assert np.isfinite(emb).all()
    assert np.isclose(np.linalg.norm(emb), 1.0, atol=1e-5) or np.isclose(np.linalg.norm(emb), 0.0, atol=1e-5)
