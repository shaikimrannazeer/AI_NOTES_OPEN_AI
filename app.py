import os
import re
import tempfile
import streamlit as st

st.set_page_config(
    page_title="AI Notes Generator",
    layout="wide",
    initial_sidebar_state="expanded",
)


def apply_theme():
    st.markdown(
        """
        <style>
        .stApp {
            background:
                radial-gradient(circle at 18% 0%, rgba(245, 200, 92, 0.22), transparent 34%),
                radial-gradient(circle at 88% 14%, rgba(148, 163, 184, 0.12), transparent 24%),
                linear-gradient(135deg, #10131a 0%, #17191f 48%, #2a2215 100%);
            color: #fff7df;
        }

        [data-testid="stHeader"] {
            background: transparent;
        }

        [data-testid="stToolbar"] {
            right: 1rem;
        }

        .block-container {
            max-width: 1120px;
            padding-top: 2.5rem;
            padding-bottom: 4rem;
        }

        [data-testid="stSidebar"] {
            background:
                linear-gradient(180deg, rgba(28, 24, 16, 0.98), rgba(15, 17, 23, 0.98));
            border-right: 1px solid rgba(245, 200, 92, 0.24);
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {
            color: #fff1c2;
        }

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] li {
            color: #f4dfaa;
            font-size: 0.95rem;
        }

        .app-hero {
            border-bottom: 1px solid rgba(245, 200, 92, 0.28);
            margin-bottom: 1.15rem;
            padding: 0.25rem 0 1.25rem;
        }

        .app-title {
            color: #fff7df;
            font-size: 3.4rem;
            font-weight: 850;
            line-height: 1.02;
            margin: 0;
        }

        .hero-visual {
            background: rgba(20, 22, 29, 0.88);
            border: 1px solid rgba(245, 200, 92, 0.3);
            border-radius: 8px;
            box-shadow: 0 24px 70px rgba(0, 0, 0, 0.34);
            min-height: 282px;
            overflow: hidden;
            position: relative;
        }

        .hero-visual::before {
            background:
                radial-gradient(circle at 24% 24%, rgba(245, 200, 92, 0.28), transparent 18%),
                linear-gradient(135deg, rgba(245, 200, 92, 0.22), rgba(255, 247, 223, 0.02));
            content: "";
            inset: 0;
            position: absolute;
        }

        .note-board {
            inset: 1.3rem;
            position: absolute;
        }

        .note-card {
            background: linear-gradient(145deg, #fff4cc, #e7b84a);
            border-radius: 8px;
            box-shadow: 0 18px 38px rgba(0, 0, 0, 0.28);
            height: 180px;
            left: 32%;
            position: absolute;
            top: 22px;
            transform: rotate(-4deg);
            width: 180px;
        }

        .note-card::before,
        .note-card::after {
            background: rgba(32, 28, 20, 0.22);
            border-radius: 999px;
            content: "";
            height: 7px;
            left: 24px;
            position: absolute;
            width: 126px;
        }

        .note-card::before {
            top: 54px;
        }

        .note-card::after {
            top: 86px;
            width: 96px;
        }

        .note-orbit {
            border: 1px solid rgba(245, 200, 92, 0.32);
            border-radius: 999px;
            height: 210px;
            left: 21%;
            position: absolute;
            top: 8px;
            transform: rotate(-13deg);
            width: 255px;
        }

        .note-dot {
            background: #f5c85c;
            border-radius: 999px;
            box-shadow: 0 0 22px rgba(245, 200, 92, 0.7);
            height: 18px;
            position: absolute;
            right: 21%;
            top: 36px;
            width: 18px;
        }

        .side-visual {
            background:
                linear-gradient(145deg, rgba(245, 200, 92, 0.22), rgba(245, 200, 92, 0.05)),
                rgba(16, 19, 26, 0.8);
            border: 1px solid rgba(245, 200, 92, 0.28);
            border-radius: 8px;
            height: 126px;
            margin-bottom: 1rem;
            position: relative;
        }

        .side-visual::before {
            background: #f5c85c;
            border-radius: 7px;
            box-shadow:
                22px 18px 0 rgba(255, 247, 223, 0.8),
                44px 36px 0 rgba(200, 146, 47, 0.9);
            content: "";
            height: 44px;
            left: 30%;
            position: absolute;
            top: 26px;
            transform: rotate(-8deg);
            width: 44px;
        }

        .side-chip {
            background: rgba(245, 200, 92, 0.11);
            border: 1px solid rgba(245, 200, 92, 0.26);
            border-radius: 8px;
            color: #fff1c2;
            font-weight: 750;
            margin: 0.55rem 0;
            padding: 0.72rem 0.85rem;
        }

        .gold-divider {
            background: rgba(245, 200, 92, 0.26);
            height: 1px;
            margin: 1rem 0;
        }

        @media (max-width: 640px) {
            .app-title {
                font-size: 2.35rem;
            }
        }

        .stTextInput label,
        .stFileUploader label {
            color: #fff1c2 !important;
            font-weight: 750 !important;
        }

        .stTextInput div[data-baseweb="input"] {
            background: rgba(24, 27, 35, 0.94);
            border: 1px solid rgba(245, 200, 92, 0.48);
            border-radius: 8px;
            box-shadow: 0 14px 42px rgba(0, 0, 0, 0.18);
        }

        .stTextInput input {
            color: #fff7df !important;
        }

        [data-testid="stFileUploaderDropzone"] {
            background: rgba(26, 29, 38, 0.9);
            border: 1px dashed rgba(245, 200, 92, 0.62);
            border-radius: 8px;
            color: #f9e8b0;
        }

        [data-testid="stFileUploaderDropzone"] button,
        .stButton button {
            background: linear-gradient(135deg, #f5c85c, #c8922f);
            border: 0;
            border-radius: 8px;
            color: #15130e;
            font-weight: 800;
            min-height: 2.65rem;
        }

        [data-testid="stFileUploaderDropzone"] button:hover,
        .stButton button:hover {
            background: linear-gradient(135deg, #ffe08a, #d49b34);
            border: 0;
            color: #15130e;
        }

        .stTabs [data-baseweb="tab-list"] {
            background: rgba(18, 21, 29, 0.72);
            border: 1px solid rgba(245, 200, 92, 0.22);
            border-radius: 8px;
            gap: 0.25rem;
            padding: 0.35rem;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 6px;
            color: #f9e8b0;
            font-weight: 750;
            min-height: 2.75rem;
        }

        .stTabs [aria-selected="true"] {
            background: rgba(245, 200, 92, 0.18);
            color: #fff7df;
        }

        .stMarkdown h1,
        .stMarkdown h2,
        .stMarkdown h3 {
            color: #fff1c2;
        }

        .stMarkdown p,
        .stMarkdown li {
            color: #f7ead0;
            font-size: 1.02rem;
            line-height: 1.65;
        }

        [data-testid="stAlert"] {
            border-radius: 8px;
            border: 1px solid rgba(245, 200, 92, 0.32);
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


apply_theme()

with st.sidebar:
    st.markdown('<div class="side-visual"></div>', unsafe_allow_html=True)
    st.markdown("### AI Notes Generator")
    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="side-chip">Summary</div>', unsafe_allow_html=True)
    st.markdown('<div class="side-chip">Search Summary</div>', unsafe_allow_html=True)
    st.markdown('<div class="side-chip">Remember Easily</div>', unsafe_allow_html=True)
    st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)
    st.caption("MP3, WAV, MP4, MKV, AVI, MPEG4")

st.title("AI Notes Generator")
st.markdown('<div class="gold-divider"></div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="hero-visual">
        <div class="note-board">
            <div class="note-orbit"></div>
            <div class="note-card"></div>
            <div class="note-dot"></div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

api_key = st.text_input("Enter OPENAI API Key", type="password")

uploaded_file = st.file_uploader(
    "Upload Audio or Video",
    type=["mp3", "wav", "mp4", "mkv", "avi"]
)

submitted = st.button("Submit", type="primary", use_container_width=True)

@st.cache_resource
def load_embeddings():
    from embeddings import get_embeddings

    return get_embeddings()


def extract_section(notes, heading):
    pattern = rf"(?is)(?:^|\n)#+\s*{re.escape(heading)}\s*\n(.*?)(?=\n#+\s+|\Z)"
    match = re.search(pattern, notes)
    return match.group(1).strip() if match else ""


def search_summary(summary, query):
    lines = [line.strip() for line in summary.splitlines() if line.strip()]
    if not query.strip():
        return summary

    matches = [line for line in lines if query.lower() in line.lower()]
    if not matches:
        return "No matching summary lines found."

    return "\n".join(f"- {line.lstrip('-* ')}" for line in matches)

if submitted:

    if not api_key:
        st.error("Please enter OpenAI API Key")
        st.stop()

    if not uploaded_file:
        st.error("Please upload an audio or video file")
        st.stop()

    try:
        from chunking import split_text
        from generator import generate_notes
        from retrieval import retrieve_docs
        from transcription import transcribe
        from vectorstore import create_vectorstore

        suffix = os.path.splitext(uploaded_file.name)[1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            temp_file.write(uploaded_file.read())
            file_path = temp_file.name

        with st.spinner("Transcribing..."):
            text = transcribe(file_path)

        if not text.strip():
            st.warning("No speech found")
            st.stop()

        with st.spinner("Splitting text..."):
            chunks = split_text(text)

        with st.spinner("Creating embeddings..."):
            embeddings = load_embeddings()

        with st.spinner("Storing vectors..."):
            vectorstore = create_vectorstore(chunks, embeddings)

        with st.spinner("Retrieving content..."):
            docs = retrieve_docs(vectorstore, "Generate notes")

        context = " ".join([doc.page_content for doc in docs])

        with st.spinner("Generating notes..."):
            notes = generate_notes(context, api_key)

        summary = extract_section(notes, "Summary")
        remember_points = extract_section(notes, "How to Remember It Easily")

        slide_1, slide_2, slide_3 = st.tabs([
            "1. AI Notes Generator",
            "2. Search Summary",
            "3. Remember Easily",
        ])

        with slide_1:
            st.header("AI Notes Generator")
            st.markdown(notes)

        with slide_2:
            st.subheader("Search From Summary Text")
            search_text = st.text_input("Search summary text")
            st.markdown(search_summary(summary or notes, search_text))

        with slide_3:
            st.subheader("How to Remember It Easily")
            st.markdown(remember_points or "Memory points were not generated. Try generating notes again.")

    except Exception as e:
        st.error(f"Error: {str(e)}")

    finally:
        if "file_path" in locals() and os.path.exists(file_path):
            os.remove(file_path)
