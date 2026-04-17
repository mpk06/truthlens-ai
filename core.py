from contract import make_result
from utils.perturb import compute_fragility
from utils.context import extract_text_from_frame, check_context
import numpy as np
import cv2

# Dummy detector (replace later with real model)


class DummyDetector:
    def predict_frame(self, frame):
        return np.random.rand()


def run_pipeline(image_path, claim):
    result = make_result()

    # Load image
    frame = cv2.imread(image_path)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    detector = DummyDetector()

    # 🔹 Fake probability (simulated)
    p_fake = detector.predict_frame(frame)
    result["p_fake"] = float(p_fake)

    # 🔹 Fragility
    fragility = compute_fragility(frame, detector)
    result["fragility"] = fragility

    # 🔹 Context
    text = extract_text_from_frame(frame)
    ctx = check_context(text, claim)
    result["context_sim"] = ctx["context_sim"]
    result["context_flag"] = ctx["context_flag"]

    # 🔹 Trust Score
    W1, W2, W3 = 0.5, 0.25, 0.25
    sim = result["context_sim"] if result["context_sim"] else 0.5

    trust_score = W1 * (1 - p_fake) + W2 * (1 - fragility) + W3 * sim
    result["trust_score"] = round(trust_score, 4)

    # 🔹 Verdict
    if trust_score > 0.65:
        result["verdict"] = "Authentic"
    elif trust_score > 0.35:
        result["verdict"] = "Uncertain"
    else:
        result["verdict"] = "Manipulated"

    return result
