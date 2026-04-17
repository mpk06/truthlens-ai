import streamlit as st
from core import run_pipeline
from PIL import Image

# Page config
st.set_page_config(page_title="TruthLens", page_icon="🔍", layout="centered")

st.markdown("""
<style>

/* LIGHT BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #f8fafc, #e2e8f0);
}

/* TEXT COLORS */
html, body, [class*="css"] {
    color: #1e293b !important;
}

/* HEADINGS */
h1, h2, h3, h4 {
    color: #0f172a !important;
}

/* CARDS */
.card {
    padding: 20px;
    border-radius: 15px;
    background-color: white;
    box-shadow: 0 4px 20px rgba(0,0,0,0.1);
    margin-top: 20px;
}

/* METRICS */
[data-testid="stMetricValue"] {
    color: #0f172a !important;
    font-size: 28px !important;
    font-weight: bold;
}

[data-testid="stMetricLabel"] {
    color: #475569 !important;
}

/* INPUT FIELDS */
input, textarea {
    color: #0f172a !important;
    background-color: white !important;
}

/* FILE UPLOAD */
section[data-testid="stFileUploader"] {
    color: #0f172a !important;
}

/* PROGRESS BAR */
.stProgress > div > div > div > div {
    background-color: #3b82f6 !important;
}

/* SUCCESS / ERROR BOX TEXT */
.stAlert {
    color: black !important;
}

</style>
""", unsafe_allow_html=True)
# Title
st.markdown(" < h1 style='text-align:center; color:#2563eb;' >🔍 TruthLens < /h1 >",
            unsafe_allow_html=True)
st.markdown("<h4>AI-powered Media Trust Analyzer</h4>", unsafe_allow_html=True)

st.divider()

# Upload
uploaded_file = st.file_uploader("📤 Upload Image", type=["jpg", "png", "jpeg"])
claim = st.text_input("📝 Enter claim about this image")

if uploaded_file and claim:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    image.save("temp.jpg")

    with st.spinner("Analyzing with AI... 🧠"):
        result = run_pipeline("temp.jpg", claim)

    st.divider()

    # 🎯 TRUST SCORE VISUAL
    score = result['trust_score']
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("📊 Trust Score")
    st.progress(score)

    if score > 0.65:
        st.success(f"✅ Authentic ({score})")
    elif score > 0.35:
        st.warning(f"⚠️ Uncertain ({score})")
    else:
        st.error(f"🚨 Manipulated ({score})")

    st.markdown("</div>", unsafe_allow_html=True)

    # 📊 METRICS
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🔍 Detailed Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Fake Prob", round(result['p_fake'], 3))
    col2.metric("Fragility", round(result['fragility'], 3))
    col3.metric("Context", result['context_sim'])

    st.markdown("</div>", unsafe_allow_html=True)

    # 🧠 AI EXPLANATION (VERY IMPORTANT FOR JUDGES)
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🧠 AI Explanation")

    explanation = f"""
    - Fake Probability indicates how likely the content is manipulated.
    - Fragility shows how stable the prediction is under small changes.
    - Context analysis checks if the image matches the claim.

    👉 Result: The content is **{result['verdict']}**
    """

    st.write(explanation)

    if result['context_flag'] == "Mismatch":
        st.error("⚠️ Context mismatch detected (image does not match claim)")
    else:
        st.success("✅ Context matches the claim")

    st.markdown("</div>", unsafe_allow_html=True)
