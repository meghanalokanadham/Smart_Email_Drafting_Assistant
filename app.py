import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

from templates import EMAIL_TEMPLATE
from styles import EMAIL_STYLES, EMAIL_LENGTHS

# Load Environment Variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini
genai.configure(api_key=API_KEY)

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

# Streamlit Page Settings
st.set_page_config(
    page_title="Smart Email Drafting Assistant",
    page_icon="📧",
    layout="centered"
)

# Title
st.title("📧 Smart Email Drafting Assistant")
st.write("Generate professional emails using AI")

# User Input
request = st.text_area(
    "Enter your email request",
    placeholder="Example: Request Leave for 3 Days"
)

# Email Style
style = st.selectbox(
    "Select Email Style",
    EMAIL_STYLES
)

# Email Length
length = st.selectbox(
    "Select Email Length",
    EMAIL_LENGTHS
)

# Generate Button
generate = st.button("Generate Email")

# Generate Email
if generate:

    if request.strip() == "":
        st.warning("Please enter a request.")
    else:

        prompt = EMAIL_TEMPLATE.format(
            style=style,
            request=request,
            length=length
        )

        with st.spinner("Generating Email..."):

            try:
                response = model.generate_content(prompt)

                st.subheader("Generated Email")

                st.text_area(
                    "Email Output",
                    response.text,
                    height=350
                )

                st.download_button(
                    label="Download Email",
                    data=response.text,
                    file_name="generated_email.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Error: {e}")