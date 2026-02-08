import pandas as pd

data = pd.read_csv("nato_phonetic_alphabet.csv")



nato_dict = {row.letter:row.code for (index, row) in data.iterrows()}

while True:
    try:
        name = input("What's your name: ").upper()
        phonetic_name = [nato_dict[letter] for letter in name]

        break
    except KeyError:
        print("Podane imię zawiera znaki z poza alfabetu")
print(phonetic_name)
