import torch
import torch.nn as nn
import torchvision.models as models

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")


# -----------------------
# CNN Encoder
# -----------------------
class EncoderCNN(nn.Module):
    def __init__(self, embed_size):
        super().__init__()
        resnet = models.resnet50(weights="DEFAULT")
        modules = list(resnet.children())[:-1]
        self.resnet = nn.Sequential(*modules)
        self.linear = nn.Linear(2048, embed_size)

    def forward(self, images):
        with torch.no_grad():
            features = self.resnet(images)
        features = features.view(features.size(0), -1)
        features = self.linear(features)
        return features


# -----------------------
# Transformer Decoder
# -----------------------
class DecoderTransformer(nn.Module):
    def __init__(self, embed_size, vocab_size):
        super().__init__()

        self.embedding = nn.Embedding(vocab_size, embed_size)

        decoder_layer = nn.TransformerDecoderLayer(
            d_model=embed_size,
            nhead=8
        )

        self.transformer = nn.TransformerDecoder(
            decoder_layer,
            num_layers=2
        )

        self.fc = nn.Linear(embed_size, vocab_size)

    def forward(self, features, captions):
        embeddings = self.embedding(captions)
        features = features.unsqueeze(0)

        output = self.transformer(
            embeddings.permute(1, 0, 2),
            features
        )

        return self.fc(output.permute(1, 0, 2))