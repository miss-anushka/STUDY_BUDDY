import streamlit as st
import google.generativeai as genai

genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

model = genai.GenerativeModel("gemini-2.0-flash")

st.title("AI-Powered Study Buddy")

notes = st.text_area("Enter notes or topic")

option = st.selectbox(
    "Choose Action",
    ["Summarize", "Generate Quiz", "Flashcards", "Explain Topic"]
)

if st.button("Generate"):

    if option == "Summarize":
        prompt = f"Summarize these notes:\n{notes}"

    elif option == "Generate Quiz":
        prompt = f"Generate 5 MCQs from:\n{notes}"

    elif option == "Flashcards":
        prompt = f"Generate flashcards from:\n{notes}"

    else:
        prompt = f"Explain this topic simply:\n{notes}"

    response = model.generate_content(prompt)

    st.subheader("Result")
    st.write(response.text)
