# Image Caption Generator — Viva Preparation Notes

These questions are a study aid based on the project-completion notes you shared. Verify every answer against your actual notebook, code, model, and report before using it in a viva. The notes mention a VGG16 + CNN feature extraction and LSTM caption-generation approach; do not claim this architecture unless your implementation uses it.

## 1. Why might VGG16 be used as an image feature extractor?
VGG16 is a CNN architecture pretrained on ImageNet. A project may reuse its learned visual representations through transfer learning instead of training an image feature extractor from scratch.

**Check:** Confirm the exact VGG16 layer used by your code and whether its weights are pretrained.

## 2. What are image features?
Image features are numerical representations extracted from an image by a vision model. A caption-generation model can use these representations as information about the image.

**Check:** Confirm the feature-vector dimensions and extraction layer in your implementation.

## 3. Why use an LSTM?
An LSTM is a recurrent neural-network architecture designed to model sequences. In caption generation, it can use previously generated words and image information to predict the next word.

## 4. What are `startseq` and `endseq`?
They are commonly used special tokens marking the beginning and end of a caption sequence.

**Check:** Confirm the exact token names used in your tokenizer and training data.

## 5. What is an embedding layer?
An embedding layer maps discrete word/token IDs to dense numerical vectors that a neural network can process.

**Check:** Confirm the embedding dimension and vocabulary handling in your code.

## 6. How can image and text information be combined?
One approach is to transform image features and text-sequence representations into compatible vectors, then combine them before predicting the next word.

**Check:** Your project notes describe adding two 256-dimensional representations. Verify the dimensions and merge operation in your model code before repeating that detail.

## 7. What is greedy search?
Greedy decoding chooses the highest-probability next token at each generation step. It is straightforward, but does not necessarily find the globally best sequence.

## 8. What is BLEU?
BLEU is an automatic metric that compares generated text with one or more reference texts using n-gram overlap and a brevity penalty.

**Check:** State the BLEU variant, evaluation data, and actual score only if you computed them.

## 9. Why use dropout?
Dropout randomly disables a fraction of units during training. It is a regularization technique that can help reduce overfitting.

## 10. What does softmax do?
Softmax converts a vector of scores (logits) into values that sum to one, commonly interpreted as a probability distribution over the vocabulary.

## 11. What are possible limitations of an image-captioning model?
Possible limitations include poor captions for images unlike the training data, missed objects or relationships, generic descriptions, and language errors. Mention only limitations you observed or can explain for your own system.

## Before your viva
- Be able to explain every major code cell or function you submitted.
- Know the dataset name, source, size, and licence/usage conditions.
- Know the exact model architecture and input/output shapes.
- Be ready to show a genuine prediction from your own model.
- Know which evaluation metrics you actually calculated.
- Clearly distinguish your own contribution from work done by teammates, mentors, or provided code.
