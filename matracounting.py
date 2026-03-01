# -------------------------------
# Sanskrit Chhand Analyzer (V1)
# -------------------------------

# Define vowel sets
short_vowels = ['a', 'i', 'u', 'R']
long_vowels  = ['A', 'I', 'U', 'e', 'E', 'o', 'O']

def is_vowel(ch):
    return ch in short_vowels or ch in long_vowels

def classify_syllables(text):
    syllables = []
    i = 0
    n = len(text)

    while i < n:
        if is_vowel(text[i]):
            vowel = text[i]
            j = i + 1

            consonant_count = 0
            has_anusvara = False
            has_visarga = False

            # Count characters until next vowel
            while j < n and not is_vowel(text[j]):
                if text[j] == 'M':
                    has_anusvara = True
                elif text[j] == 'h':
                    has_visarga = True
                else:
                    consonant_count += 1
                j += 1

            # Determine Laghu/Guru
            if vowel in long_vowels:
                weight = 2
            elif has_anusvara or has_visarga:
                weight = 2
            elif consonant_count >= 2:
                weight = 2
            else:
                weight = 1

            syllables.append(weight)
            i = j
        else:
            i += 1

    # Pāda-final gurutva
    if len(syllables) > 0:
        syllables[-1] = 2

    return syllables


def check_anushtubh_pada(pattern):
    if len(pattern) != 8:
        return False, "Not 8 syllables"

    # 5th syllable should be Laghu (index 4)
    if pattern[4] != 1:
        return False, "5th syllable should be Laghu"

    # 6th syllable should be Guru (index 5)
    if pattern[5] != 2:
        return False, "6th syllable should be Guru"

    return True, "Matches basic Anuṣṭubh constraints"


# -------------------------------
# Run Program
# -------------------------------

text = input("Enter transliterated pāda: ")

pattern = classify_syllables(text)

print("Syllable pattern (1=Laghu, 2=Guru):", pattern)

result, message = check_anushtubh_pada(pattern)
print("Meter Check:", message)
