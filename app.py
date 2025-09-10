import streamlit as st
from utils import rewrite_text_with_tone, text_to_speech

st.set_page_config(page_title="EchoVerse Audiobook Tool", layout="centered")

st.title("🎧 EchoVerse  AI Audiobook Creation Tool")

text_option = st.radio("Input Method", ["Paste Text", "Upload .txt file"])

if text_option == "Paste Text":
    input_text = st.text_area("Enter your text here")
else:
    uploaded_file = st.file_uploader("Upload .txt file", type=['txt'])
    if uploaded_file is not None:
        input_text = uploaded_file.read().decode('utf-8')
    else:
        input_text = ""

if input_text:
    st.subheader("Select Tone:")
    tone = st.selectbox("Tone Options", ["Neutral", "Suspenseful", "Inspiring"])

    if st.button("Generate Audiobook"):
        with st.spinner("Rewriting text..."):
            rewritten_text = rewrite_text_with_tone(input_text, tone)

        st.subheader("Original vs Rewritten Text")
        st.write("**Original Text:**")
        st.write(input_text)
        st.write("**Rewritten Text:**")
        st.write(rewritten_text)

        with st.spinner("Generating audio..."):
            audio_data = text_to_speech(rewritten_text)

        st.audio(audio_data, format='audio/mp3')

        st.download_button(
            label="Download Audio (.mp3)",
            data=audio_data,
            file_name='echoverse_free_audiobook.mp3',
            mime='audio/mp3'
        )
        st.success("Audiobook generated successfully!")

