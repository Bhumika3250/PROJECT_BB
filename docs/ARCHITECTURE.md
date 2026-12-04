# Architecture Notes — Image Caption Generator

This is a documentation template, not proof that the described architecture was implemented. Confirm each stage against the actual project code before publishing it as the system architecture.

## Candidate workflow

```text
Input image
    |
    v
Image preprocessing
    |
    v
CNN feature extractor
    |
    v
Image feature representation
    |
    +------------------------------+
                                   |
Caption text -> tokenization -> sequence model (LSTM)
                                   |
                                   v
                         Next-word prediction
                                   |
                                   v
                         Generated caption
```

## Confirm these details from your implementation
- CNN architecture and exact feature-extraction layer:
- Preprocessing steps and expected image dimensions:
- Dataset name and caption format:
- Tokenizer and vocabulary size:
- Sequence length and padding strategy:
- LSTM configuration:
- How image and text features are combined:
- Decoding strategy:
- Evaluation method and actual results:

Do not fill in guessed values. If a component was not implemented, say so or remove it.
