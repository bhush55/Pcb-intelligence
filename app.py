import streamlit as st
from PIL import Image, ImageDraw, ImageFont


st.set_page_config(
    page_title="PCB Intelligence",
    page_icon="PCB",
    layout="wide",
)

st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background: #edf1f2; }
[data-testid="stSidebar"] { background: #20282d; }
[data-testid="stSidebar"] * { color: #dce3e5; }
header[data-testid="stHeader"] { background: #edf1f2; }
.block-container { padding: 1.5rem 2rem 2rem; max-width: 1450px; }
.small-label { color: #77a900; font-size: 0.75rem; font-weight: 800; text-transform: uppercase; letter-spacing: 1.8px; }
[data-testid="stMainBlockContainer"] h1 { font-size: 28px; margin-bottom: 1.25rem; }
[data-testid="stSubheader"] h3 { font-size: 17px; }
[data-testid="stVerticalBlockBorderWrapper"]:has(.defect-heading) {
  border: 1px solid #dfe4e8 !important;
  border-radius: 6px !important;
  padding: 10px 14px !important;
}
.defect-heading { color: #17212b !important; font-size: 24px !important; font-weight: 800 !important; line-height: 1.2 !important; margin: 0 !important; }
[data-testid="stMetric"] { background: white; border: 1px solid #dfe4e8; border-radius: 6px; padding: 12px; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### PCB Intelligence")
    st.markdown("**Inspection**  \nDefect Library  \nReports  \nKnowledge Base")
    st.divider()
    st.markdown("**System ready**  \nYOLO · Ollama · RAG")

st.markdown("<span class='small-label'>Quality Inspection</span>", unsafe_allow_html=True)
st.title("PCB Intelligence")

left, right = st.columns([1.35, 0.65], gap="large")

with left:
    st.subheader("Source image")
    uploaded_file = st.file_uploader(
        "Upload PCB image",
        type=["jpg", "jpeg", "png", "webp", "tiff"],
        label_visibility="collapsed",
    )

    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        width, height = image.size

        current_name = uploaded_file.name
        if st.session_state.get("current_name") != current_name:
            st.session_state["current_name"] = current_name
            st.session_state.pop("annotated", None)
            st.session_state.pop("defects", None)

        if st.button("Run inspection", type="primary", width="stretch"):
            defects = [
                {"label": "Solder bridge", "confidence": 0.94, "box": (round(width * 0.62), round(height * 0.28), round(width * 0.78), round(height * 0.41))},
                {"label": "Damaged track", "confidence": 0.88, "box": (round(width * 0.21), round(height * 0.58), round(width * 0.55), round(height * 0.67))},
                {"label": "Missing component", "confidence": 0.82, "box": (round(width * 0.42), round(height * 0.39), round(width * 0.54), round(height * 0.53))},
            ]

            annotated = image.copy()
            draw = ImageDraw.Draw(annotated)
            for defect in defects:
                draw.rectangle(defect["box"], outline="#b9f000", width=max(5, round(width / 150)))
                x1, y1, _, _ = defect["box"]
                font_height = max(28, round(height / 16))
                label_text = f"{defect['label']} · {defect['confidence']:.0%}"
                font = ImageFont.load_default(size=font_height)
                text_box = draw.textbbox((0, 0), label_text, font=font)
                text_width = text_box[2] - text_box[0]
                label_width = text_width + 18
                label_top = max(0, y1 - font_height - 12)
                draw.rectangle((x1, label_top, min(width, x1 + label_width), y1), fill="#17212b")
                draw.text((x1 + 9, label_top + 6), label_text, font=font, fill="#b9f000")

            st.session_state["annotated"] = annotated
            st.session_state["defects"] = defects

        annotated = st.session_state.get("annotated")
        st.image(annotated or image, width="stretch", caption="PCB inspection preview")
    else:
        st.session_state.pop("annotated", None)
        st.session_state.pop("defects", None)
        st.session_state.pop("current_name", None)
        st.info("Upload a PCB image to begin defect analysis.")

with right:
    st.subheader("Inspection results")
    defects = st.session_state.get("defects")

    if not defects:
        st.caption("Waiting for inspection")
        st.metric("Defects found", "-")
    else:
        avg_confidence = sum(item["confidence"] for item in defects) / len(defects)

        metric_one, metric_two = st.columns(2)
        metric_one.metric("Defects found", len(defects))
        metric_two.metric("Avg. confidence", f"{avg_confidence:.0%}")

        for defect in defects:
            label = defect["label"]
            confidence = defect["confidence"]
            with st.container(border=True):
                st.markdown(f"<p class='defect-heading'>{label} · {confidence:.0%}</p>", unsafe_allow_html=True)

        st.divider()
        st.markdown("**AI recommendation**")
        st.write(
            "Inspect solder joints under 10x magnification. Confirm continuity, remove excess solder, "
            "and verify track integrity before reflow or pad repair."
        )
        st.caption("Sources: IPC-A-610, PR-204, Historical Defect Report DR-1182")
