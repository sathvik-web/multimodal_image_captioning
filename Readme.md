# Multimodal Image Captioning using Vision Transformer + Transformer Decoder

## Project Overview

This project implements a multimodal image captioning system using a pretrained BLIP (Bootstrapped Language-Image Pretraining) model. The system generates natural language descriptions for input images.

The architecture internally consists of:

- Vision Transformer (ViT) encoder for extracting image features
- Transformer-based text decoder for caption generation
- Cross-attention mechanism for multimodal alignment

---

## Architecture

Image → Vision Transformer Encoder → Image Embeddings → Transformer Decoder → Caption

The decoder predicts words sequentially using either:

- Greedy decoding
- Beam search

---

## Dataset

Flickr8k dataset:
- 8,000 images
- 5 captions per image
- Official test split used for evaluation

---

## Evaluation Metrics

We evaluated the model using:

- BLEU score (n-gram overlap)
- ROUGE-L score (longest common subsequence)

---

## Results (Flickr8k Test Set)

| Method  | BLEU   | ROUGE-L |
|----------|--------|----------|
| Greedy   | 0.1455 | 0.3120   |
| Beam     | 0.1799 | 0.3606   |

Beam search improves structural similarity and caption coherence.

