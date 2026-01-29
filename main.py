"""
        A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
I       E K M F L G D Q V Z N T O W Y H X U S P A I B R C J
II      A J D K S I R U X B L H W T M C Q G Z N P Y F V O E
III     B D F H J L C P R T X V Z N Y E I W G A K M U S Q O
IV      E S O V P Z J A Y Q U I R H X L N F T G K D C M W B
V       V Z B R G I T Y U P S D N H L X A W M J Q O F E C K
"""

import json


def show_main_menu():
    separator = "*" * 33
    menu_items = [
        "1. Create an encrypted message",
        "2. Read the decrypted message",
        "3. Delete message",
        "4. Close Enigma Machine",
    ]

    print("\tWelcome to Enigma Machine!")
    print(separator)
    for item in menu_items:
        print(item)
    print(separator)


def parse_rotors(path: str = "./pack/rotors.json") -> tuple:
    with open(path, "r") as file:
        rotors = json.load(file)
        return rotors["rotor#1"], rotors["rotor#2"], rotors["rotor#3"]


def roll_right(rotor: str) -> str:
    return rotor[25] + rotor[0:25]


def save_message_to_file(message: str, path: str) -> None:
    try:
        with open(path, "w") as file:
            file.write(message)
    except FileExistsError:
        print("File already exists")


def write_message() -> str:
    message_text = input("Message: ")
    message_pure_text = ""
    for char in message_text:
        if char.isalpha():
            message_pure_text += char
    return message_pure_text.upper()


def message_coding(message: str) -> str:

    for symbol in range(len(message)):
        symbol_number = ord(message[symbol])
        print(f"{message[symbol]}: {symbol_number}")

        if symbol % 3 == 0:
            pass
        elif symbol % 2 == 0:
            pass
        else:
            pass


if __name__ == "__main__":

    rotor1, rotor2, rotor3 = parse_rotors()
    print(rotor2)
    print(roll_right(rotor2))

    print(message_coding(write_message()))
