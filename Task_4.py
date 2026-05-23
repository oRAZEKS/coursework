import matplotlib.pyplot as plt


# ============================================
# SCRAMBLER: Bi = Ai XOR Bi-3 XOR Bi-5
# ============================================
def scramble(bits):

    scrambled = []

    for i in range(len(bits)):

        ai = int(bits[i])

        b3 = scrambled[i - 3] if i >= 3 else 0
        b5 = scrambled[i - 5] if i >= 5 else 0

        bi = ai ^ b3 ^ b5

        scrambled.append(bi)

    return ''.join(map(str, scrambled))


# ============================================
# BINARY TO HEX
# ============================================
def binary_to_hex(binary):

    while len(binary) % 4 != 0:
        binary += '0'

    return hex(int(binary, 2))[2:].upper()


# ============================================
# NRZ ENCODING
# ============================================
def nrz_encode(bits):

    signal = []

    for bit in bits:

        if bit == '1':
            signal.append(1)

        else:
            signal.append(-1)

    return signal


# ============================================
# MANCHESTER ENCODING
# ============================================
def manchester_encode(bits):

    signal = []

    for bit in bits:

        if bit == '1':
            signal.extend([1, -1])

        else:
            signal.extend([-1, 1])

    return signal


# ============================================
# DRAW SIGNAL
# ============================================
def draw_signal(signal, title):

    x = list(range(len(signal)))

    plt.figure(figsize=(14, 3))

    plt.step(x, signal, where='post')

    plt.title(title)

    plt.xlabel("Time")

    plt.ylabel("Level")

    plt.grid(True)

    plt.ylim(-1.5, 1.5)

    plt.show()


# ============================================
# SPECTRUM
# ============================================
def spectrum(bitrate, encoding):

    if encoding == "NRZ":

        f_min = bitrate / 100
        f_max = bitrate / 2

    elif encoding == "Manchester":

        f_min = bitrate / 2
        f_max = bitrate

    else:
        return None

    f_avg = (f_min + f_max) / 2

    bandwidth = f_max - f_min

    return f_min, f_max, f_avg, bandwidth


# ============================================
# MAIN
# ============================================
def main():

    print("Введите двоичное сообщение:")

    source = input().strip()

    # ========================================
    # SCRAMBLING
    # ========================================
    scrambled = scramble(source)

    # ========================================
    # HEX
    # ========================================
    hex_value = binary_to_hex(scrambled)

    print("\n===== СКРЕМБЛИРОВАНИЕ =====")

    print("\nИсходное сообщение:")
    print(source)

    print("\nСкремблированное сообщение:")
    print(scrambled)

    print("\nHEX:")
    print(hex_value)

    print("\nДлина сообщения:")
    print(f"{len(scrambled)} бит")
    print(f"{len(scrambled)/8:.2f} байт")

    # ========================================
    # FIRST 4 BYTES
    # ========================================
    first4 = scrambled[:32]

    print("\nПервые 4 байта:")
    print(first4)

    # ========================================
    # NRZ
    # ========================================
    nrz = nrz_encode(first4)

    # ========================================
    # MANCHESTER
    # ========================================
    man = manchester_encode(first4)

    # ========================================
    # DRAW
    # ========================================
    draw_signal(nrz, "NRZ")

    draw_signal(man, "Manchester")

    # ========================================
    # SPECTRUM
    # ========================================
    bitrate = 1_000_000_000

    nrz_data = spectrum(bitrate, "NRZ")

    man_data = spectrum(bitrate, "Manchester")

    print("\n===== NRZ =====")

    print(f"Fmin = {nrz_data[0]:.2f} Гц")
    print(f"Fmax = {nrz_data[1]:.2f} Гц")
    print(f"Favg = {nrz_data[2]:.2f} Гц")
    print(f"Bandwidth = {nrz_data[3]:.2f} Гц")

    print("\n===== Manchester =====")

    print(f"Fmin = {man_data[0]:.2f} Гц")
    print(f"Fmax = {man_data[1]:.2f} Гц")
    print(f"Favg = {man_data[2]:.2f} Гц")
    print(f"Bandwidth = {man_data[3]:.2f} Гц")

    # ========================================
    # CONCLUSION
    # ========================================
    print("\n===== ВЫВОД =====")

    print("Полином x^5 + x^3 + 1")
    print("уменьшает количество длинных")
    print("последовательностей одинаковых бит.")

    print("\nNRZ использует меньшую")
    print("полосу пропускания.")

    print("Manchester обеспечивает")
    print("лучшую синхронизацию.")

    print("\nПосле скремблирования")
    print("NRZ становится более эффективным.")


if __name__ == "__main__":
    main()