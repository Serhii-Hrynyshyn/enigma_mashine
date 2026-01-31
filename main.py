"""
        A B C D E F G H I J K L M N O P Q R S T U V W X Y Z
I       E K M F L G D Q V Z N T O W Y H X U S P A I B R C J
II      A J D K S I R U X B L H W T M C Q G Z N P Y F V O E
III     B D F H J L C P R T X V Z N Y E I W G A K M U S Q O

"""

import json


def show_main_menu():
    separator = "*" * 33
    menu_items = [
        "1. Create an encrypted message",
        "2. Read the decrypted message",
        "3. Read terms",
        "4. Close Enigma Machine",
    ]
    print("\tWelcome to Enigma Machine!")
    print(separator)
    for item in menu_items:
        print(item)
    print(separator)


def show_terms() -> None:
    print("""
    
   An electrical pathway is a route for current to travel. 
   By manipulating this phenomenon the Enigma machine was able to 
   scramble messages.[25] The mechanical parts act by forming a varying 
   electrical circuit. When a key is pressed, one or more rotors rotate on 
   the spindle. On the sides of the rotors are a series of electrical 
   contacts that, after rotation, line up with contacts on the other rotors or 
   fixed wiring on either end of the spindle. When the rotors are properly
   aligned, each key on the keyboard is connected to a unique electrical
   pathway through the series of contacts and internal wiring. Current,
   typically from a battery, flows through the pressed key, into the newly 
   configured set of circuits and back out again, ultimately lighting one 
   display lamp, which shows the output letter. For example, when encrypting
   a message starting ANX..., the operator would first press the A key, 
   and the Z lamp might light, so Z would be the first letter of the 
   ciphertext. The operator would next press N, and then X in the same 
   fashion, and so on. 
    
    """)


def parse_rotors(path: str = "./pack/rotors.json") -> tuple:
    with open(path, "r") as file:
        rotors = json.load(file)
        return rotors["rotor#1"], rotors["rotor#2"], rotors["rotor#3"]


def roll_right(rotor: str) -> str:
    """Rotate rotor one step to the right."""
    return rotor[25] + rotor[0:25]


def save_message_to_file(message: str, path: str) -> None:
    try:
        with open(path, "a+") as file:
            file.write(f"{message}\n")
    except FileExistsError:
        print("File already exists")


def write_message() -> str:
    text = input("\nMessage: \n\t")
    return "".join(c for c in text if c.isalpha()).upper()


def message_coding(
    message: str,
    rotor1: str,
    rotor2: str,
    rotor3: str,
) -> str:
    result_message_string = ""
    rotor1_counter, rotor2_counter, rotor3_counter = 0, 0, 0
    rotor_step_counter = 1

    for symbol in range(len(message)):
        symbol_number = ord(message[symbol])  # ASCII symbol number

        if rotor_step_counter == 3:
            rotor_step_counter = 1
            result_message_string += rotor3[symbol_number - 65]
            roll_right(rotor1)
            if rotor3_counter == 25:
                rotor3_counter = 0

        elif rotor_step_counter == 2:
            rotor_step_counter = 3
            result_message_string += rotor2[symbol_number - 65]
            rotor2_counter += 1

            if rotor2_counter == 25:
                roll_right(rotor3)
                rotor2_counter = 0
                rotor1_counter += 1
        else:
            rotor_step_counter = 2
            result_message_string += rotor1[symbol_number - 65]
            rotor1_counter += 1
            rotor1 = roll_right(rotor1)

            if rotor1_counter == 25:
                roll_right(rotor2)
                rotor1_counter = 0
                rotor2_counter += 1

    return result_message_string


def message_decoding(message: str, rotor1: str, rotor2: str, rotor3: str) -> str:
    result_message_string = ""
    rotor1_counter, rotor2_counter, rotor3_counter = 0, 0, 0
    rotor_step_counter = 1
    origin_rotor_1 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    origin_rotor_2 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    origin_rotor_3 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    for symbol in message:
        if rotor_step_counter == 3:
            rotor_step_counter = 1
            position_in_rotor = rotor3.index(symbol)
            result_message_string += origin_rotor_3[position_in_rotor]
            roll_right(rotor1)
            if rotor3_counter == 25:
                rotor3_counter = 0
        elif rotor_step_counter == 2:
            rotor_step_counter = 3
            position_in_rotor = rotor2.index(symbol)
            result_message_string += origin_rotor_2[position_in_rotor]
            rotor2_counter += 1
            if rotor2_counter == 25:
                roll_right(rotor3)
                roll_right(origin_rotor_3)
                rotor2_counter = 0
                rotor1_counter += 1
        else:
            rotor_step_counter = 2
            position_in_rotor = rotor1.index(symbol)
            result_message_string += origin_rotor_1[position_in_rotor]
            rotor1_counter += 1
            rotor1 = roll_right(rotor1)
            if rotor1_counter == 25:
                roll_right(rotor2)
                roll_right(origin_rotor_2)
                rotor1_counter = 0
                rotor2_counter += 1
    return result_message_string


def main():
    rotor1, rotor2, rotor3 = parse_rotors()
    while True:
        show_main_menu()
        try:
            match input("Enter your choice: ").strip():
                case "1":
                    message = write_message()
                    encrypted_message = message_coding(message, rotor1, rotor2, rotor3)
                    print(f"Encrypted message:\n\t{encrypted_message}\n")
                    save_message_to_file(encrypted_message, "./pack/log.txt")
                case "2":
                    message = write_message()
                    encrypted_message = message_decoding(
                        message, rotor1, rotor2, rotor3
                    )
                    print(f"Decoding message:\n\t{encrypted_message}\n")
                case "3":
                    show_terms()
                case "4":
                    break
                case _:
                    print("Invalid input")

        except ValueError:
            print("Enter correct value")


if __name__ == "__main__":
    main()
