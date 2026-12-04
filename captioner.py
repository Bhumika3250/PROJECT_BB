"""Shared code: text cleaning, vocabulary, image features and caption generation."""
import json
import numpy as np


def clean_caption(text):
    text = "".join(ch if ch.isalpha() else " " for ch in text.lower())
    words = [w for w in text.split() if len(w) > 1]
    return "startseq " + " ".join(words) + " endseq"


def build_vocab(captions):
    """word -> number. 0 is kept for padding."""
    words = sorted({w for c in captions for w in c.split()})
    return {w: i for i, w in enumerate(words, start=1)}


def encode(text, vocab, max_length):
    """Words to numbers, padded with zeros at the END (needed for GPU LSTM)."""
    ids = [vocab[w] for w in text.split() if w in vocab][:max_length]
    return ids + [0] * (max_length - len(ids))


def build_cnn():
    """VGG16 without its last layer: gives 4096 features per image."""
    from keras.applications.vgg16 import VGG16
    from keras.models import Model
    base = VGG16()
    return Model(inputs=base.inputs, outputs=base.layers[-2].output)


def load_image(source):
    """source: file path or uploaded file. Returns a preprocessed 224x224 array."""
    from PIL import Image
    from keras.applications.vgg16 import preprocess_input
    img = Image.open(source).convert("RGB").resize((224, 224), Image.NEAREST)
    return preprocess_input(np.array(img, dtype="float32"))


def predict_caption(model, feature, vocab, max_length):
    """Greedy search: pick the most likely next word until 'endseq'."""
    index_to_word = {i: w for w, i in vocab.items()}
    words = ["startseq"]
    for _ in range(max_length - 1):
        seq = np.array([encode(" ".join(words), vocab, max_length)])
        probs = model([feature, seq], training=False)
        word = index_to_word.get(int(np.argmax(probs[0])))
        if word is None or word == "endseq":
            break
        words.append(word)
    return " ".join(words[1:])


def save_vocab(path, vocab, max_length):
    with open(path, "w") as f:
        json.dump({"vocab": vocab, "max_length": max_length}, f)


def load_vocab(path):
    with open(path) as f:
        data = json.load(f)
    return data["vocab"], data["max_length"]
