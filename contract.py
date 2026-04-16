# contract.py
# Shared data contract — agreed by both before coding starts
# DO NOT modify without informing your partner

def make_result():
    """Returns the empty result dict both modules write into."""
    return {
        "video_path": None,       # str — set by Person 1
        "scores": [],             # list[float] — per-frame scores, Person 1
        "timeline_path": None,    # str — path to saved PNG, Person 1
        # float in [0,1] — mean fake probability, Person 1
        "p_fake": None,
        # float in [0,1] — normalized variance, Person 2
        "fragility": None,
        # float in [0,1] — cosine similarity, Person 2
        "context_sim": None,
        "context_flag": None,     # str — "Mismatch" or "OK", Person 2
        "trust_score": None,      # float in [0,1] — computed in core.py
        "verdict": None,          # str — "Authentic" / "Uncertain" / "Manipulated"
    }
