import itertools
from collections import Counter
import math

# English letter frequencies (from most to least common)
ENGLISH_FREQ_ORDER = 'ETAOINSHRDLCUMWFGYPBVKJXQZ'

# Simplified quadgram scoring (mocked)
def score_text(text):
    # Simple score based on frequency of common English words
    common_words = ['the', 'and', 'that', 'have', 'for', 'not', 'with', 'you', 'this']
    score = 0
    for word in common_words:
        score += text.count(word)
    return score

# Map ciphertext letters to guessed English letters
def generate_mapping(ciphertext, top_n=10):
    # Frequency analysis
    letter_counts = Counter(c for c in ciphertext.upper() if c.isalpha())
    most_common = [pair[0] for pair in letter_counts.most_common()]

    # Start mapping the most common letters
    possible_mappings = []
    for perm in itertools.permutations(ENGLISH_FREQ_ORDER[:len(most_common)], len(most_common)):
        mapping = dict(zip(most_common, perm))
        possible_mappings.append(mapping)
        if len(possible_mappings) >= top_n * 5:
            break
    return possible_mappings

def apply_mapping(ciphertext, mapping):
    result = ''
    for char in ciphertext:
        if char.upper() in mapping:
            mapped = mapping[char.upper()]
            result += mapped.lower() if char.islower() else mapped
        else:
            result += char
    return result

def decrypt(ciphertext, top_k=5):
    mappings = generate_mapping(ciphertext, top_k)
    scored_plaintexts = []

    for mapping in mappings:
        plaintext = apply_mapping(ciphertext, mapping)
        score = score_text(plaintext.lower())
        scored_plaintexts.append((score, plaintext))

    # Sort and return top_k results
    scored_plaintexts.sort(reverse=True)
    return scored_plaintexts[:top_k]

if __name__ == "__main__":
    # Example ciphertext (monoalphabetic)
    ciphertext = input("Enter the ciphertext: ")
    top_n = int(input("How many top plaintexts do you want to see? "))

    results = decrypt(ciphertext, top_n)

    print("\nTop", top_n, "Possible Plaintexts:")
    for i, (score, text) in enumerate(results, 1):
        print(f"{i}: {text}")
