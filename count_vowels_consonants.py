s="studying"
vowel_count=0
consonant_count=0
for char in s:
    if char in "aeiou":
        vowel_count+=1
    else:
        consonant_count+=1
print("vowels",vowel_count)
print("consonants",consonant_count)