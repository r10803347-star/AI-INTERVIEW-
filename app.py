
import streamlit as st
from groq import Groq

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🤖",
    layout="wide"
)

# ==================================
# PREMIUM UI DESIGN - CSS
# ==================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #0D2B52 0%, #1D5BA6 100%);
    color: white;
}

/* Main Heading */
.main-title {
    font-size: 42px;
    font-weight: 900;
    text-align: center;
    background: linear-gradient(90deg, #00D4FF, #38BDF8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    padding: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #A5DFF5;
    font-size: 16px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B1F35, #123653);
}

/* Sidebar Expanders */
[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: #163653;
    border: 1px solid #00D4FF;
    border-radius: 12px;
}

/* Cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: rgba(22, 54, 83, 0.55);
    border: 1px solid #17658A;
    border-radius: 15px;
    padding: 12px;
}

/* Text */
h1, h2, h3, p, label {
    color: white !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #00D4FF, #008CFF);
    color: #071426;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    padding: 12px 25px;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #00A8CC;
    color: white;
    transform: scale(1.03);
}

/* Dropdown */
div[data-baseweb="select"] > div {
    background-color: #163653;
    color: white;
    border-radius: 10px;
    border: 1px solid #00A8CC;
}

/* Radio Buttons */
div[role="radiogroup"] label {
    color: white !important;
}

/* Output Table */
.stMarkdown table {
    width: 100%;
    border-collapse: collapse;
}

.stMarkdown th {
    background-color: #007FA8;
    color: white;
    padding: 12px;
}

.stMarkdown td {
    background-color: #102B46;
    color: white;
    padding: 12px;
    border: 1px solid #17658A;
}

/* Divider */
hr {
    border-color: #17658A;
}

</style>
""", unsafe_allow_html=True)


# ==================================
# SIDEBAR - PROFILE
# ==================================

with st.sidebar:

    st.title("👨‍💻 My Portfolio")

    with st.expander("👤 Tab 1 - My Profile", expanded=True):

        st.markdown("### RAJKUMAR.S")

        st.write("🎓 **Year:** 3rd Year")

        st.write("🏫 **College:** Sethu Institute of Technology")

        st.markdown("### Self Introduction")

        st.write(
            "I am a third-year B.Tech Artificial Intelligence "
            "and Data Science student interested in Python, "
            "Artificial Intelligence and Machine Learning. "
            "I enjoy developing innovative projects and "
            "improving my technical skills."
        )

    with st.expander("📂 Tab 2 - Project Description", expanded=True):

        st.markdown("### AI Interview Assistant")

        st.write(
            "This project is an AI-powered interview assistant "
            "developed using Python, Streamlit and Groq API. "
            "It generates technical interview questions based "
            "on the selected job role and difficulty level."
        )


# ==================================
# MAIN HEADER
# ==================================

st.markdown(
    '<div class="main-title">🤖 AI INTERVIEW ASSISTANT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Personal AI-Powered Interview Preparation Partner</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Created by RAJKUMAR.S</div>',
    unsafe_allow_html=True
)

st.divider()


# ==================================
# JOB ROLE SELECTION
# ==================================

with st.container(border=True):

    st.subheader("🎯 Interview Configuration")

    role = st.selectbox(
        "Select Job Role",
        [
            "Python developer",
            "Java developer",
            "Data Analyst",
            "Full stack developer"
        ]
    )

    difficulty = st.selectbox(
        "Select Difficulty Level",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )


# ==================================
# AI MODEL SELECTION
# ==================================

with st.container(border=True):

    st.subheader("🧠 Select AI Model")

    model_option = st.radio(
        "Choose your preferred AI model",
        [
            "OpenAI GPT-OSS 120B",
            "OpenAI GPT-OSS 20B",
            "Qwen 3.8 27B"
        ]
    )

    models = {
        "OpenAI GPT-OSS 120B": "openai/gpt-oss-120b",
        "OpenAI GPT-OSS 20B": "openai/gpt-oss-20b",
        "Qwen 3.8 27B": "qwen/qwen3.8-27b"
    }

    selected_model = models[model_option]


# ==================================
# GROQ API CONNECTION
# ==================================

key = st.secrets["GROQ_API_KEY"]

client = Groq(api_key=key)


# ==================================
# GENERATE INTERVIEW QUESTIONS
# ==================================

if st.button("🚀 Generate Interview Questions"):

    prompt = f"""
    Generate exactly 5 technical interview questions
    for the job role: {role}.

    Difficulty level: {difficulty}.

    For each question provide:

    1. Interview question.
    2. What the interviewer is looking for.

    Present the output as a professional Markdown table
    with three columns:

    Number | Interview Question | What the Interviewer is Looking For

    Give relevant technical questions.
    """

    try:

        with st.spinner("🤖 AI is preparing your interview questions..."):

            response = client.chat.completions.create(

                model=selected_model,

                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a professional technical interviewer "
                            "with 10 years of experience. "
                            "Generate accurate and relevant interview questions."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0.7
            )

            output = response.choices[0].message.content

        st.success("✅ Interview Questions Generated Successfully!")

        st.divider()

        st.subheader(
            f"📋 {role} - Interview Questions (5)"
        )

        st.markdown(output)

    except Exception as e:

        st.error(f"Something went wrong: {e}")
