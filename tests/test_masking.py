import numpy as np

from forgery_pipeline.masking import mask_face_region


def test_mask_face_region_applies_fill():
    img = np.ones((8, 8, 3), dtype=np.uint8) * 255
    out = mask_face_region(img, (2, 2, 6, 6), fill_value=0)
    assert np.all(out[2:6, 2:6] == 0)
    assert np.all(out[:2, :2] == 255)


def test_mask_face_region_clips_bbox():
    img = np.ones((5, 5, 3), dtype=np.uint8) * 7
    out = mask_face_region(img, (-2, -2, 3, 3), fill_value=0)
    assert np.all(out[0:3, 0:3] == 0)
