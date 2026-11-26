# Experiment 5 - Word Frequency Analysis

import nltk
from collections import Counter
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')

text = input("Enter text: ")
words = word_tokenize(text.lower())
frequency = Counter(words)

print("Word Frequency:")
print(frequency)
