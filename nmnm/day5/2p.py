
import string

paragraph = input("Enter a paragraph: ")

# Convert to lowercase
paragraph = paragraph.lower()

# Remove punctuation
for p in string.punctuation:
    paragraph = paragraph.replace(p, "")

# Split into words
words = paragraph.split()

# Total number of words
print("Total words:", len(words))

# Find unique words
unique = set(words)
print("Unique words:", len(unique))

# Count frequency using dictionary
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

# Ignore 'is' and 'and'
maximum = 0
most_word = ""

for word in frequency:
    if word not in ["is", "and"]:
        if frequency[word] > maximum:
            maximum = frequency[word]
            most_word = word

print("Most frequent word:", most_word,
      "(", maximum, "times)")

# Find words occurring only once
once = []

for word in frequency:
    if frequency[word] == 1:
        once.append(word)

once.sort()

print("Words occurring once:", once)
