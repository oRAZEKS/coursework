
codes = {
    'А': 'C0', 'Б': 'C1', 'В': 'C2', 'Г': 'C3', 'Д': 'C4',
    'Е': 'C5', 'Ж': 'C6', 'З': 'C7', 'И': 'C8', 'Й': 'C9',
    'К': 'CA', 'Л': 'CB', 'М': 'CC', 'Н': 'CD', 'О': 'CE',
    'П': 'CF', 'Р': 'D0', 'С': 'D1', 'Т': 'D2', 'У': 'D3',
    'Ф': 'D4', 'Х': 'D5', 'Ц': 'D6', 'Ч': 'D7', 'Ш': 'D8',
    'Щ': 'D9', 'Ъ': 'DA', 'Ы': 'DB', 'Ь': 'DC', 'Э': 'DD',
    'Ю': 'DE', 'Я': 'DF',

    'а': 'E0', 'б': 'E1', 'в': 'E2', 'г': 'E3', 'д': 'E4',
    'е': 'E5', 'ж': 'E6', 'з': 'E7', 'и': 'E8', 'й': 'E9',
    'к': 'EA', 'л': 'EB', 'м': 'EC', 'н': 'ED', 'о': 'EE',
    'п': 'EF', 'р': 'F0', 'с': 'F1', 'т': 'F2', 'у': 'F3',
    'ф': 'F4', 'х': 'F5', 'ц': 'F6', 'ч': 'F7', 'ш': 'F8',
    'щ': 'F9', 'ъ': 'FA', 'ы': 'FB', 'ь': 'FC', 'э': 'FD',
    'ю': 'FE', 'я': 'FF',

    ' ': '20',
    ',': '2C',
    '.': '2E',

    '0': '30', '1': '31', '2': '32', '3': '33', '4': '34',
    '5': '35', '6': '36', '7': '37', '8': '38', '9': '39'
}


message = input("Введите сообщение: ")

hex_codes = []
bin_codes = []

for symbol in message:
    if symbol in codes:
        hex_code = codes[symbol]
        bin_code = bin(int(hex_code, 16))[2:].zfill(8)

        hex_codes.append(hex_code)
        bin_codes.append(bin_code)
    else:
        print(f"Символ '{symbol}' отсутствует в таблице кодировки.")


print("\nИсходное сообщение:")
print(message)

print("\nВ шестнадцатеричном коде:")
print(' '.join(hex_codes))

print("\nВ двоичном коде:")
print(' '.join(bin_codes))


length_bytes = len(hex_codes)
length_bits = length_bytes * 8

print(f"\nДлина сообщения: {length_bytes} байт ({length_bits} бит)")