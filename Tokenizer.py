import json


class Tokenizer:
    def __init__(self, corpus=None):
        self.vocab = {"<UNK>": 0}
        if corpus:
            for sentence in corpus:
                for word in sentence.lower().strip().split():
                    if word not in self.vocab:
                        self.vocab[word] = len(self.vocab)
        self.id_to_word = {idx: word for word, idx in self.vocab.items()}

    def encode(self, text):
        return [self.vocab.get(word, 0) for word in text.lower().strip().split()]

    def decode(self, ids):
        words = [self.id_to_word.get(idx, "<UNK>") for idx in ids]
        return " ".join(words)

    def save(self, filepath):
        with open(filepath, "w") as f:
            json.dump(self.vocab, f)

    def load(self, filepath):
        with open(filepath, "r") as f:
            self.vocab = json.load(f)
        self.id_to_word = {idx: word for word, idx in self.vocab.items()}


if __name__ == "__main__":
    tok1 = Tokenizer(["Learn Python", "learn AI"])
    tok1.save("vocab.json")

    tok2 = Tokenizer()
    tok2.load("vocab.json")
    encoded = tok2.encode("Learn AI now")
    print("Encoded:", encoded)
    print("Decoded:", tok2.decode(encoded))
