import streamlit as st
import os
from groq import Groq

# Edit these lines to change the title or the AI model
APP_TITLE = "My AI Helper"
MODEL = "openai/gpt-oss-20b"

st.title(APP_TITLE)

# This tries to get your secret key from Render's settings
api_key = os.environ.get("GROQ_API_KEY")

if not api_key:
    # If the key isn't found, show a friendly message
    st.error("Oops! The AI key is missing. Please check your app settings.")
else:
    # Set up the connection to the AI
    client = Groq(api_key=api_key)

    # The buttons and text box
    task = st.radio("What would you like to do?", ["Summarize", "Translate", "Write"])
    user_input = st.text_area("Enter your text here:")

    if st.button("Go"):
        if not user_input:
            st.warning("Please enter some text to start.")
        else:
            try:
                # Ask the AI to do the task
                prompt = f"{task} this text: {user_input}"
                response = client.chat.completions.create(
                    messages=[{"role": "user", "content": prompt}],
                    model=MODEL,
                )
                # Show the AI's answer
                st.write(response.choices[0].message.content)
            except Exception:
                # If something goes wrong, show a friendly error
                st.error("Sorry, something went wrong. Please try again.")
