
symbol_as_str = input("введите символ: ")
symbol = symbol_as_str[0]




if symbol >= "a" and symbol <= "z":
    print("это английская буква! маленькая")

elif symbol >= "A" and symbol <= "Z":
    print("это английская буква! большая")

elif symbol >= "0" and symbol <= "9":
    print("это цифра")

else:
    print("это неизвестный символ")