text=input("Enter a string: ")
vowels=0
consonants=0
vowels_list="aeiouAEIOU"
for char in text:
    if char.isalpha():
        if char in vowels_list:
            vowels+=1
        else:
            consonants+=1
print("Number of vowels:", vowels)
print("Number of consonants:", consonants)