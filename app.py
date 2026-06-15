import streamlit as st
from deep_translator import GoogleTranslator

# Page Configuration
st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌐",
    layout="centered"
)

# Title
st.title("🌐 Language Translation Tool")

st.write("Translate text from one language to another.")

# Languages Dictionary
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Chinese": "zh-CN",
    "Japanese": "ja"
}

# Source Language
source_lang = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

# Target Language
target_lang = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

# Input Text
text = st.text_area(
    "Enter Text",
    height=150
)

# Translate Button
if st.button("Translate"):
    
    if text.strip():

        translated_text = GoogleTranslator(
            source=languages[source_lang],
            target=languages[target_lang]
        ).translate(text)

        st.success("Translation Completed Successfully!")

        st.text_area(
            "Translated Text",
            translated_text,
            height=150
        )

    else:
        st.warning("Please enter some text.")
    