print("Dzień dobry.")
meme_dict = {
            "CRINGE": "Coś wyjątkowo dziwnego lub zawstydzającego",
            "LOL": "Częsta reakcja na coś zabawnego",
            "ROFL": "odpowiedź na żart",
            "SHEESH": "lekka dezaprobata",
            "CREEPY": "straszny, złowieszczy",
            "AGGRO": "stać się agresywnym/zły",
            "NULL": "nic"
            }
while True:
    word = input("Wpisz słowo, którego nie rozumiesz (używaj wielkich liter!): ")
    if word in meme_dict.keys():
        # Co powinniśmy zrobić, jeśli słowo zostało znalezione?
        print(meme_dict[word])
    elif word == "koniec" or word == "KONIEC":
        break
    else:
        # Co powinniśmy zrobić, jeśli słowo nie zostało znalezione?
        print('Nie ma takiego słowa.')
    
print("Do widzenia!")
