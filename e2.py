# Experiment 6 - Morphological Parsing

import nltk

nltk.download('averaged_perceptron_tagger_eng')

sentence = input("Enter a sentence: ")
words = sentence.split()
pos_tags = nltk.pos_tag(words)

print("\nMorphological Parsing")
print("-" * 35)
print("{:<15} {:<10}".format("Word", "POS"))
print("-" * 35)
for word, tag in pos_tags:
    print("{:<15} {:<10}".format(word, tag))
