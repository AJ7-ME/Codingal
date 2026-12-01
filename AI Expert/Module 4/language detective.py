import math
from collections import Counter
from samples import SAMPLES
THRESHOLD = 0.15
def char_trigrams(text):
    text = " " + text.lower() + " "
    return Counter(text[i:i+3] for i in range(len(text)-2))
PROFILES = {}
for language, text in SAMPLES.items():
    PROFILES[language] = char_trigrams(text)
def cosine(p, q):
    dot = sum(p[g] * q[g] for g in p if g in q)
    a = math.sqrt(sum(v*v for v in p.values()))
    b = math.sqrt(sum(v*v for v in q.values()))
    if a == 0 or b == 0:
        return 0
    return dot / (a * b)
def rank_languages(text):
    mystery = char_trigrams(text)
    scores = {}
    for language, profile in PROFILES.items():
        scores[language] = cosine(mystery, profile)
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)
def detect(text):
    ranked = rank_languages(text)
    if not ranked or ranked[0][1] < THRESHOLD:
        return "Unknown"
    return ranked[0][0]
def clues(text, language):
    if language not in PROFILES:
        return []
    mystery = char_trigrams(text)
    shared = []
    for gram in mystery:
        if gram in PROFILES[language]:
            shared.append(gram)
    return shared[:6]
CASE_FILES = [
    ("The library is closed on Sundays but the café is open.", "English"),
    ("¿Dónde está la estación de tren? Necesito comprar un billete.", "Spanish"),
    ("Ieri sera abbiamo mangiato una pizza buonissima con gli amici.", "Italian"),
    ("Je voudrais un croissant et un chocolat chaud.", "French"),
    ("Ich habe heute keine Zeit.", "German"),
    ("आज मौसम बहुत अच्छा है।", "Hindi"),
    ("Yaar aaj bahut garmi hai, chalo ice cream khaane chalte hain.", "Hinglish")
    ]
def play():
    score = 0
    for i, (text, answer) in enumerate(CASE_FILES, 1):
        print("\nCase", i, ":", text)
        guess = input("Guess the language: ").strip().title()
        found = detect(text)
        if guess == answer:
            print("Correct!")
            score += 1
        print("Detective:", found)
        print("Answer:", answer)
        print("Clues:", clues(text, found))
    print("\nYour Score:", score, "/", len(CASE_FILES))
if __name__ == "__main__":
    play()
    print("\nTry your own text ")
    while True:
        text = input("\nEnter text (or 'exit' to quit): ")
        if text.lower() == "exit":
            print("Exiting the language detective. Goodbye!")
            break
        for language, score in rank_languages(text):
            print(language, ":", round(score, 2))