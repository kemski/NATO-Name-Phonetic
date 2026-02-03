import pandas as pd

data = pd.read_csv("nato_phonetic_alphabet.csv")

name = input("What's your name: ")

nato_dict = {row.letter:row.code for (index, row) in data.iterrows()}

for letter in name.upper():
    for (key, value) in nato_dict.items():
        if key == letter:
            print(f"Your NATO-Alphabet letter for your Name {value}")

