"""depth.py — depth maps for 2.5D parallax on still photos (2026-12-21, owner: "build test depth").

Our Shorts are built from Wikimedia photos and paintings, moved with a slow zoom and drift (render.Shot). A flat move
looks like what it is, a picture. With a depth map, render.Shot moves near things a little further than far things
as the camera drifts and pushes in, the "3D photo" look the bigger devotional and history channels use, so a temple
gopuram stands out from the sky behind it.

Model: Depth Anything V2 **Small**, Apache-2.0, int8 ONNX export by onnx-community, on CPU with onnxruntime
(~0.7 s a photo on a Mac, a few seconds on a GitHub runner). NEVER swap in V2 Base/Large/Giant: those weights are
CC-BY-NC-4.0, not for a monetised channel. The 27 MB model downloads once per run into katha/.cache.

A/B (make.depth_on): half the stories by a hash of the story key, recorded as "depth" in the ledger, so it splits
independently of the v1/v2 edit A/B (odd/even dates). Any failure here leaves that shot on the flat move.
"""
import hashlib
import os
from pathlib import Path

import cv2
import numpy as np

URL = "https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model_quantized.onnx"
MODEL = Path(os.environ.get("DEPTH_MODEL") or Path(__file__).resolve().parent / ".cache" / "depth_v2_small_q.onnx")
SIDE = 518                  # the model's training resolution (short side), a multiple of 14
MEAN = np.array([0.485, 0.456, 0.406], np.float32)
STD = np.array([0.229, 0.224, 0.225], np.float32)
_sess = None
_failed = None              # the first error; later shots fail fast instead of retrying a dead download per shot
_cache = {}


def _session():
    global _sess, _failed
    if _failed:
        raise RuntimeError(f"depth unavailable this run: {_failed}")
    if _sess is None:
        try:
            _sess = _load()
        except Exception as e:
            _failed = f"{type(e).__name__}: {str(e)[:80]}"
            raise
    return _sess


def _load():
    import onnxruntime as ort
    if not MODEL.exists():
        import requests
        MODEL.parent.mkdir(parents=True, exist_ok=True)
        r = requests.get(URL, timeout=(10, 90))
        r.raise_for_status()
        part = MODEL.with_suffix(".part")
        part.write_bytes(r.content)
        part.rename(MODEL)
        print(f"[depth] model downloaded ({len(r.content) / 1e6:.0f} MB)")
    so = ort.SessionOptions()
    so.intra_op_num_threads = os.cpu_count() or 2
    so.log_severity_level = 3
    return ort.InferenceSession(str(MODEL), so, providers=["CPUExecutionProvider"])


def estimate(rgb):
    """Nearness of every pixel of `rgb` (H x W x 3 uint8): 0 = farthest, 1 = nearest, float32, gently smoothed so the
    warp stretches soft edges instead of tearing at object outlines."""
    h, w = rgb.shape[:2]
    s = SIDE / min(h, w)
    nh = max(14, int(round(h * s / 14)) * 14)
    nw = max(14, int(round(w * s / 14)) * 14)
    if max(nh, nw) > 2 * SIDE:                        # very long panoramas: cap the long side
        k = 2 * SIDE / max(nh, nw)
        nh, nw = max(14, int(nh * k) // 14 * 14), max(14, int(nw * k) // 14 * 14)
    small = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_AREA)
    key = hashlib.md5(small.tobytes()).hexdigest()
    d = _cache.get(key)
    if d is None:
        x = ((small.astype(np.float32) / 255.0 - MEAN) / STD).transpose(2, 0, 1)[None]
        sess = _session()
        d = np.squeeze(sess.run(None, {sess.get_inputs()[0].name: x})[0]).astype(np.float32)
        lo, hi = np.percentile(d, 2), np.percentile(d, 98)
        d = np.clip((d - lo) / max(hi - lo, 1e-6), 0, 1)
        _cache[key] = d
    d = cv2.resize(d, (w, h), interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(d, (0, 0), max(w, h) * 0.01)
