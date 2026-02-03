import pandas as pd

data = pd.read_csv("nato_phonetic_alphabet.csv")

name = input("What's your name: ")

for letter in name.upper():
    for (index, row) in data.iterrows():
        if row.letter == letter:
            print(f"Your NATO-Alphabet letter for your Name {row.code}")