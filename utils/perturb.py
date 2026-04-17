import numpy as np
import cv2


def apply_perturbations(frame):
    perturbed = []

    # Noise
    noise = np.random.normal(0, 10, frame.shape).astype(np.float32)
    noisy = np.clip(frame.astype(np.float32) + noise, 0, 255).astype(np.uint8)
    perturbed.append(noisy)

    # Blur
    perturbed.append(cv2.GaussianBlur(frame, (5, 5), 0))

    # Brightness
    bright = np.clip(frame.astype(np.float32) * 1.2, 0, 255).astype(np.uint8)
    perturbed.append(bright)

    return perturbed


def compute_fragility(frame, detector):
    variants = [frame] + apply_perturbations(frame)

    scores = []
    for v in variants:
        score = detector.predict_frame(v)
        scores.append(score)

    return float(np.var(scores))
