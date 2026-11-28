meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            "VDD": "Abreviação de verdade",
            "BISCOITAR": "Postar algo apenas para chamar a atenção",
            "HATER": "Pessoa que está constantemente criticando os outros",
            "VLW": "Abreviação da palavra valeu",
            }

word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print('Palavra não encontrada')
