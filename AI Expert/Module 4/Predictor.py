import math
from collections import Counter, defaultdict
from pathlib import Path
import random

BOOKS = {
    "alice": "alice.txt", 
    "sherlock": "sherlock.txt",
}
def load_words(filename):
    text = (Path(__file__).parent / filename).read_text().lower()
    words = []
    for word in text.split():
        word = word.strip(".,!?;:\"'()[]{}<>")
        if word:
            words.append(word)
    return words
def build_word_(words):
    unigrams = Counter(words)
    bigrams = defaultdict(Counter)
    trigrams = defaultdict(Counter)
    for a, b in zip(words, words[1:]):
        bigrams[a][b] += 1
    for a, b, c in zip(words, words[1:], words[2:]):
        trigrams[(a, b)][c] += 1
    return unigrams, bigrams, trigrams
def suggest(model, typed, k=5):
    unigrams, bigrams, trigrams = model
    if len(typed) >= 2 and (typed[-2], typed[-1]) in trigrams:
        counter = trigrams[(typed[-2], typed[-1])]
    elif len(typed) >= 1 and typed[-1] in bigrams:
        counter = bigrams[typed[-1]]
    else:
        counter = unigrams
    total = sum(counter.values())
    return [ 
        (word, count / total) for word, count in counter.most_common(k)
    ]
def generate(model, start, length=10, greedy=False):
    typed = start.split().lower()
    for i in range(length):
        options = suggest(model, typed, k=10)
        if not options:
            break
        if greedy:
            
            next_word = options[0][0]
        else:
            next_word = random.choices(
                [word for word, prob in options],
                weights=[prob for word, prob in options]
            )[0]
        typed.append(next_word)
    return " ".join(typed)
def keyboard(model):
    typed = []
    while True:
        options = suggest(model, typed)
        print("\nSentence so far:", " ".join(typed) or "(empty)")
        for i, (word, prob) in enumerate(options, 1):
            print(f"[{i}] {word} ({prob:.2%})")
        choice = input("Choose a word by number 1, 2, 3, 4, 5 (or Enter to quit): ").lower().strip()
        if choice == "":
            break
        if choice in ["1", "2", "3", "4", "5"]:
            typed.append(options[int(choice) - 1][0])
        else:
            typed.extend(choice.split())
    print("\nFinal sentence:", " ".join(typed))
models = {}
for author, filename in BOOKS.items():
    words = load_words(filename)
    models[author] = build_word_(words)
    print(author, "-", len(words), "words")
print("\nWord predictions:")

for start in ["the", "i am", "said the"]:
    for author, model in models.items():
        suggestions = suggest(model, start.split())

        result = ", ".join(
            f"{word} ({probability:.0%})"
            for word, probability in suggestions
        )

        print(start, "-", author, ":", result)

# Generate sentences
print("\nSentence generation:")
print("Greedy:", generate(models["alice"], "alice was", greedy=True))
print("Random:", generate(models["alice"], "alice was"))

# Choose a keyboard
author = input("\nChoose alice or sherlock: ").lower().strip()

if author not in models:
    author = "alice"