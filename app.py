import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

st.title("Note summary and quiz generator")
st.markdown("Upload upto 3 images to generate note summary and quiz.")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your note",
        type = ['jpg','jpeg','png'],
        accept_multiple_files=True
    )


    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            col = st.columns(len(images))
            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    selected = st.selectbox(
        "Enter the difficulty of your quiz",
        ("Easy","Medium","Hard"),
        index = None
    )

    # if selected:
    #     st.markdown(f"You selected **{selected}** for difficulty")
    # else:
    #     st.error("You must select a difficulty")

    pressed = st.button("Click the button to initiate AI",type="primary")


if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected:
        st.error("You must select a difficulty")

    if images and selected:
        # note
        images = [Image.open(img) for img in images]
        with st.container(border=True):
            st.subheader("Your note")
            with st.spinner("AI is working for you"):
                generated_notes = note_generator(images)
                st.markdown(generated_notes)
            
        # note
        with st.container(border=True):
            st.subheader("Audio transcription")
            generated_notes = generated_notes.replace("#","")
            generated_notes = generated_notes.replace("*","")
            generated_notes = generated_notes.replace("-","")
            generated_notes = generated_notes.replace("`","")
            with st.spinner("AI is working for you"):
                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)

        # note
        with st.container(border=True):
            st.subheader(f"Your quiz ({selected})")

            with st.spinner("AI is working for you"):
                quizzes = quiz_generator(images,selected)
                st.markdown(quizzes)