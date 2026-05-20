import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Barbie Movie Extractor 💖",
    page_icon="🎀",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background: linear-gradient(to bottom right, #ffb6d9, #ffd6ec);
}

/* Title */
.main-title {
    text-align: center;
    font-size: 45px;
    font-weight: bold;
    color: #ff1493;
    margin-bottom: 10px;
}

/* Subtitle */
.sub-title {
    text-align: center;
    font-size: 18px;
    color: #c71585;
    margin-bottom: 30px;
}

/* Text Area */
textarea {
    background-color: #fff0f7 !important;
    color: #880e4f !important;
    border-radius: 15px !important;
    border: 2px solid #ff69b4 !important;
    font-size: 16px !important;
}

/* Button */
.stButton > button {
    width: 100%;
    background-color: #ff1493;
    color: white;
    font-size: 18px;
    border-radius: 15px;
    border: none;
    padding: 12px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #ff69b4;
    color: white;
}

/* Output Box */
.output-box {
    background-color: #fff0f7;
    padding: 20px;
    border-radius: 20px;
    border: 3px solid #ff69b4;
    color: #880e4f;
    font-size: 18px;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown(
    "<div class='main-title'>🎀 Barbie Movie Extractor 💖</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-title'>Paste any movie paragraph and extract magical movie details ✨</div>",
    unsafe_allow_html=True
)

# ---------------- MODEL ----------------
model = init_chat_model(
    "mistral-medium-3-5",
)

# ---------------- PROMPT TEMPLATE ----------------
prompt = ChatPromptTemplate.from_messages([

    ("system",
     "You are an expert movie information extractor."),

    ("human",
     """
     Extract useful information from the movie paragraph.

     Return:
     - Movie Name
     - Genre
     - Main Actors
     - Release Year
     - Story Summary
     - Overall Mood
     - Rating Mentioned

     Paragraph:
     {movie_paragraph}
     """)
])

# ---------------- INPUT ----------------
para = st.text_area(
    "🎬 Enter Movie Paragraph",
    height=250,
    placeholder="Paste your movie paragraph here..."
)

# ---------------- BUTTON ----------------
if st.button("💖 Extract Movie Details"):

    if para.strip() == "":
        st.warning("Please enter a movie paragraph 🎀")

    else:

        with st.spinner("✨ Extracting movie magic..."):

            final_prompt = prompt.invoke(
                {"movie_paragraph": para}
            )

            response = model.invoke(final_prompt)

            st.markdown(
                f"""
                <div class='output-box'>
                {response.content}
                </div>
                """,
                unsafe_allow_html=True
            )