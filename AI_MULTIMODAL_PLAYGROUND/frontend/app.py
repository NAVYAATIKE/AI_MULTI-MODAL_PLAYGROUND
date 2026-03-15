import streamlit as st
import requests


st.markdown(
    """
    <style>
    /* Page background */
    .stApp {
        background-color: #f0f8ff;  /* Light blue */
    }

    /* Green button */
    div.stButton > button:first-child {
        background-color: #4CAF50;
        color: white;
    }

    /* Text area styling */
    textarea {
        font-size: 16px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


st.title("🤖 AI Multi Model Playground")


prompt = st.text_area("Enter your question")

model = st.selectbox(
    "Select Model",
    ["groq", "google", "all"]
)


if st.button("Generate Response"):

    response = requests.post(
        "http://127.0.0.1:8000/generate",
        json={
            "prompt": prompt,
            "model": model
        }
    )

    if response.status_code == 200:

        result = response.json()

        if model == "all":
            st.subheader("Groq Response")
            st.write(result["groq"]["response"])
            st.markdown(f"**Response Time: {result['groq']['response_time']} seconds**")

            st.subheader("Google Response")
            st.write(result["google"]["response"])
            st.markdown(f"**Response Time: {result['google']['response_time']} seconds**")

        else:
            st.subheader("Response")
            st.write(result["response"])
            st.markdown(f"**Response Time: {result['response_time']} seconds**")

    else:
        st.error("Backend Error")