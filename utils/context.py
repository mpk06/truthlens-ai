import easyocr
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load models
reader = easyocr.Reader(['en'], gpu=False)
model = SentenceTransformer('all-MiniLM-L6-v2')


def extract_text_from_frame(frame):
    result = reader.readtext(frame, detail=0)
    return " ".join(result)


def check_context(text, claim):
    if not text or not claim:
        return {"context_sim": None, "context_flag": "No data"}

    emb1 = model.encode([text])
    emb2 = model.encode([claim])

    sim = cosine_similarity(emb1, emb2)[0][0]

    flag = "Mismatch" if sim < 0.5 else "OK"

    return {
        "context_sim": float(sim),
        "context_flag": flag
    }
