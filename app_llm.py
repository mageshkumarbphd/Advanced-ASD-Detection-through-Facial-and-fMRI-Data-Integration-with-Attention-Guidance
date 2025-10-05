import os
import streamlit as st
from openai import OpenAI

# Initialize OpenAI client using environment variable
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="ASD Detection LLM Platform", layout="wide")
st.title("🧠 Autism Detection Assistant with LLM Support")
st.markdown("This platform provides **ASD detection insights** along with literature-backed explanations from PubMed-style references.")

# Textbox for user query
user_query = st.text_area("Enter your query (e.g., Explain the role of fMRI in autism detection):")

if st.button("Get Explanation"):
    if user_query.strip():
        with st.spinner("Generating explanation..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": "You are an expert medical assistant. Provide PubMed-style literature backed explanations."},
                        {"role": "user", "content": user_query}
                    ],
                    max_tokens=500
                )
                explanation = response.choices[0].message["content"]
                st.subheader("Explanation")
                st.write(explanation)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a query before submitting.")
