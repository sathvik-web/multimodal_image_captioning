
import os
from PIL import Image
from nltk.translate.bleu_score import sentence_bleu
from rouge_score import rouge_scorer
from backend.model import captioner

# 🔹 PATHS (CHANGE IF NEEDED)
IMAGES_PATH = r"C:\Users\sathv\Downloads\Flickr8k_Dataset\Flicker8k_Dataset"
CAPTIONS_FILE = r"C:\Users\sathv\Downloads\Flickr8k_text\Flickr8k.token.txt"
TEST_FILE = r"C:\Users\sathv\Downloads\Flickr8k_text\Flickr_8k.testImages.txt"

# Load captions
captions_dict = {}

with open(CAPTIONS_FILE, "r") as f:
    for line in f:
        img_name, caption = line.strip().split("\t")
        img_name = img_name.split("#")[0]

        if img_name not in captions_dict:
            captions_dict[img_name] = []
        captions_dict[img_name].append(caption.lower())

# Load test images
with open(TEST_FILE, "r") as f:
    test_images = [line.strip() for line in f.readlines()]

# Use first 50 test images
test_images = test_images[:30]

scorer = rouge_scorer.RougeScorer(['rougeL'], use_stemmer=True)

total_bleu_g = 0
total_bleu_b = 0
total_rouge_g = 0
total_rouge_b = 0

print("Evaluating on Flickr8k TEST split...\n")

for img_name in test_images:

    img_path = os.path.join(IMAGES_PATH, img_name)

    if img_name not in captions_dict:
        continue

    image = Image.open(img_path).convert("RGB")

    reference = captions_dict[img_name][0]

    # Greedy
    greedy_caption = captioner.generate_caption(image, method="greedy").lower()

    # Beam
    beam_caption = captioner.generate_caption(image, method="beam").lower()

    # BLEU
    from nltk.translate.bleu_score import SmoothingFunction

    smooth = SmoothingFunction().method1

    bleu_g = sentence_bleu(
    [reference.split()],
    greedy_caption.split(),
    weights=(0.5, 0.5, 0, 0),   # BLEU-2
    smoothing_function=smooth
)

    bleu_b = sentence_bleu(
    [reference.split()],
    beam_caption.split(),
    weights=(0.5, 0.5, 0, 0),
    smoothing_function=smooth
)

    # ROUGE
    rouge_g = scorer.score(reference, greedy_caption)['rougeL'].fmeasure
    rouge_b = scorer.score(reference, beam_caption)['rougeL'].fmeasure

    total_bleu_g += bleu_g
    total_bleu_b += bleu_b
    total_rouge_g += rouge_g
    total_rouge_b += rouge_b

n = len(test_images)

print("===== FINAL RESULTS (TEST SET) =====")
print(f"Greedy BLEU: {total_bleu_g / n:.4f}")
print(f"Beam BLEU:   {total_bleu_b / n:.4f}")
print(f"Greedy ROUGE-L: {total_rouge_g / n:.4f}")
print(f"Beam ROUGE-L:   {total_rouge_b / n:.4f}")