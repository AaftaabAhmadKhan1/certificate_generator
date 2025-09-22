import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io

# --- Streamlit Config ---
st.set_page_config(page_title="Certificate Generator", layout="wide")

# --- Centered Header ---
st.markdown(
    "<h1 style='text-align: center; color: #4B0082; font-size:60px;'>🏆 A Token Of Appreciation For Our Champs</h1>",
    unsafe_allow_html=True
)

# --- Layout ---
left, right = st.columns([5, 8])

# --- Load certificate template ---
TEMPLATE_PATH = "certificate.jpg"  # put your certificate.jpg in same folder
cert_template = Image.open(TEMPLATE_PATH)

# --- Session state for click count ---
if "clicks" not in st.session_state:
    st.session_state["clicks"] = 0

# --- Function to render certificate ---
def render_certificate(name_input):
    preview = cert_template.copy()
    draw = ImageDraw.Draw(preview)
    try:
        font = ImageFont.truetype("arial.ttf", 80)  # slightly smaller font
    except OSError:
        font = ImageFont.load_default()
    text_x = preview.width // 2
    text_y = preview.height // 2 + 155  # adjust vertical position
    if name_input.strip():
        draw.text((text_x, text_y), name_input, fill="black", font=font, anchor="mm")
    return preview

# --- Right Column: Input & Download ---
with right:
    name = st.text_input(
        "Enter your name:",
        st.session_state.get("name", ""),
        key="name_input",
        on_change=lambda: st.session_state.update(name=st.session_state.name_input)
    )

    if not name.strip():
        st.warning("⚠️ Please enter a name to enable download.")
        disabled = True
    else:
        disabled = False

    # Render certificate for download
    preview = render_certificate(name)
    buf = io.BytesIO()
    preview.save(buf, format="JPEG")
    byte_im = buf.getvalue()

    downloaded = st.download_button(
        label="📥 Generate & Download",
        data=byte_im,
        file_name=f"{name}-certificate.jpg" if name.strip() else "certificate.jpg",
        mime="image/jpeg",
        disabled=disabled,
        key="download_btn"
    )

    # Gradient button styling
    st.markdown(
        """
        <style>
        div[data-testid="stDownloadButton"] > button {
            font-size: 22px;
            font-weight: bold;
            padding: 12px 40px;
            border-radius: 12px;
            background: linear-gradient(45deg, #FF512F, #DD2476);
            color: white;
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
            transition: transform 0.2s;
        }
        div[data-testid="stDownloadButton"] > button:hover {
            transform: scale(1.05);
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    if downloaded and name.strip():
        st.session_state["clicks"] += 1

# --- Left Column: Short Preview ---
with left:
    preview_resized = render_certificate(name).resize(
        (500, int(500 * cert_template.height / cert_template.width))
    )  # width 300px, height proportional
    st.image(preview_resized, caption="Certificate Preview", use_container_width=False)

# --- Sidebar Stats ---
st.sidebar.markdown("<h3 style='font-size:28px;'>📊 Stats</h3>", unsafe_allow_html=True)
st.sidebar.markdown(f"<p style='font-size:22px;'>Total Downloads: {st.session_state['clicks']}</p>", unsafe_allow_html=True)
