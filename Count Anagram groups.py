# Line 1: Read 'n' (number of words)
n = int(input())

# Line 2: Read words
words = input().split()

# Set to keep track of unique character patterns
groups = set()

for word in words:
    # Sort the letters of the word (e.g., 'eat' -> 'aet')
    sorted_word = "".join(sorted(word))
    # Add to set (duplicates automatically ignored)
    groups.add(sorted_word)

# Output total count of anagram groups
print(len(groups))
