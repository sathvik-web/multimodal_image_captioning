from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import torch

class ImageCaptioner:
    def __init__(self):
        self.processor = None
        self.model = None
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def load_model(self):
        if self.model is None:
            self.processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
            self.model = BlipForConditionalGeneration.from_pretrained(
                "Salesforce/blip-image-captioning-base"
            ).to(self.device)

    def generate_caption(self, image: Image.Image, method="beam"):
        if self.model is None:
            self.load_model()

        inputs = self.processor(image, return_tensors="pt").to(self.device)

        if method == "greedy":
            out = self.model.generate(**inputs, max_length=50, num_beams=1)
        else:
            out = self.model.generate(**inputs, max_length=50, num_beams=5)

        return self.processor.decode(out[0], skip_special_tokens=True)

captioner = ImageCaptioner()