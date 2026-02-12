import itertools
from collections import Counter
import tkinter as tk
from tkinter import messagebox, scrolledtext

ENGLISH_FREQ_ORDER = 'ETAOINSHRDLCUMWFGYPBVKJXQZ'

# Score plaintexts based on common English words
def score_text(text):
    common_words = ['the', 'and', 'that', 'have', 'for', 'not', 'with', 'you', 'this']
    score = 0
    for word in common_words:
        score += text.count(word)
    return score

# Generate mappings using frequency analysis
def generate_mapping(ciphertext, top_n=10):
    letter_counts = Counter(c for c in ciphertext.upper() if c.isalpha())
    most_common = [pair[0] for pair in letter_counts.most_common()]
    possible_mappings = []

    for perm in itertools.permutations(ENGLISH_FREQ_ORDER[:len(most_common)], len(most_common)):
        mapping = dict(zip(most_common, perm))
        possible_mappings.append(mapping)
        if len(possible_mappings) >= top_n * 5:
            break
    return possible_mappings

# Apply mapping to ciphertext
def apply_mapping(ciphertext, mapping):
    result = ''
    for char in ciphertext:
        if char.upper() in mapping:
            mapped = mapping[char.upper()]
            result += mapped.lower() if char.islower() else mapped
        else:
            result += char
    return result

# Decrypt using generated mappings
def decrypt(ciphertext, top_k=5):
    mappings = generate_mapping(ciphertext, top_k)
    scored_plaintexts = []

    for mapping in mappings:
        plaintext = apply_mapping(ciphertext, mapping)
        score = score_text(plaintext.lower())
        scored_plaintexts.append((score, plaintext))

    scored_plaintexts.sort(reverse=True)
    return scored_plaintexts[:top_k]

# GUI Functionality
def run_decryption():
    ciphertext = input_text.get("1.0", tk.END).strip()
    try:
        top_n = int(top_n_entry.get())
        if not ciphertext:
            raise ValueError("Ciphertext cannot be empty.")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number and ciphertext.")
        return

    results = decrypt(ciphertext, top_n)
    output_text.config(state=tk.NORMAL)
    output_text.delete("1.0", tk.END)
    for i, (score, text) in enumerate(results, 1):
        output_text.insert(tk.END, f"{i}. {text}\n\n")
    output_text.config(state=tk.DISABLED)

# Tkinter GUI setup
app = tk.Tk()
app.title("Monoalphabetic Cipher Decryptor")
app.geometry("700x600")
app.configure(bg="#f0f0f0")

# Input Label & Text Area
tk.Label(app, text="Enter Ciphertext:", font=("Arial", 12), bg="#f0f0f0").pack(pady=5)
input_text = scrolledtext.ScrolledText(app, height=8, wrap=tk.WORD, font=("Courier", 12))
input_text.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)

# Entry for number of top plaintexts
frame = tk.Frame(app, bg="#f0f0f0")
frame.pack(pady=10)
tk.Label(frame, text="Top results:", font=("Arial", 11), bg="#f0f0f0").pack(side=tk.LEFT)
top_n_entry = tk.Entry(frame, width=5, font=("Arial", 12))
top_n_entry.insert(0, "5")
top_n_entry.pack(side=tk.LEFT, padx=5)

# Decrypt Button
tk.Button(app, text="Decrypt", command=run_decryption, bg="#4CAF50", fg="white", font=("Arial", 12), width=12).pack(pady=10)

# Output Label & Text Area
tk.Label(app, text="Possible Plaintexts:", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(pady=5)
output_text = scrolledtext.ScrolledText(app, height=12, wrap=tk.WORD, font=("Courier", 12))
output_text.pack(padx=10, pady=5, fill=tk.BOTH, expand=True)
output_text.config(state=tk.DISABLED)

app.mainloop()
