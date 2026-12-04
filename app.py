"""Web app. Run with:  streamlit run app.py"""
import time
import numpy as np
import streamlit as st
from keras.models import load_model
from captioner import build_cnn, load_image, load_vocab, predict_caption

st.set_page_config(page_title="Image Caption Generator")


@st.cache_resource(show_spinner="Loading models (first time takes a few minutes)...")
def load_everything():
    model = load_model("caption_model.keras", compile=False)
    vocab, max_length = load_vocab("vocab.json")
    return build_cnn(), model, vocab, max_length


st.title("Image Caption Generator")
st.write("Upload a photo. A CNN (VGG16) reads the image and an LSTM writes the caption.")

file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])
if file:
    st.image(file)
    cnn, model, vocab, max_length = load_everything()
    start = time.time()
    feature = cnn(np.expand_dims(load_image(file), 0), training=False)
    caption = predict_caption(model, feature, vocab, max_length)
    st.success(caption.capitalize() if caption else "No caption generated")
    st.caption(f"Generated in {time.time() - start:.2f} seconds")
