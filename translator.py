import streamlit as st
from googletrans import Translator

translator = Translator()

st.title("Language Translation Tool")

text = st.text_area("Enter text")

source = st.selectbox(
    "Source Language",
    ["en","hi","te","ta","fr"]
)

target = st.selectbox(
    "Target Language",
    ["te","en","hi","ta","fr"]
)

if st.button("Translate"):
    translation = translator.translate(
        text,
        src=source,
        dest=target
    )

    st.success("Translated Text:")
    st.write(translation.text)