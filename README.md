 Word tokenizer from scratch

A tokenizer built in python with JSON vocabulary.

How It Works:
- Builds a vocabulary dictionary from a training corpus and reserves ID 0 for unknown tokens (<UNK>).
- Encodes text into integer token IDs and decodes IDs back into text.
- Saves and reloads trained vocabularies as JSON files.

Quickstart:

    from tokenizer import Tokenizer

    tok = Tokenizer(["Learn Python", "learn AI"])
    tok.save("vocab.json")

    loaded_tok = Tokenizer()
    loaded_tok.load("vocab.json")

    ids = loaded_tok.encode("Learn AI now")
    print(ids)                    # [1, 3, 0]
    print(loaded_tok.decode(ids)) # "learn ai <UNK>"

Next Step:
Upgrade from word level tokenization to Byte Pair Encoding (BPE) subword tokenization so unseen word endings do not become <UNK>.
