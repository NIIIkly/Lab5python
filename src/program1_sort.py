# Програма 1: Правильне сортування

UA_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
LAT_ALPHABET = "abcdefghijklmnopqrstuvwxyz"

UA_INDEX = {ch: i for i, ch in enumerate(UA_ALPHABET)}
LAT_INDEX = {ch: i for i, ch in enumerate(LAT_ALPHABET)}

def sort_key(s: str):
    """
    Ключ сортування:
    1) Спочатку українські слова/фрази (за першою літерою укр алфавіту),
       незалежно від регістру.
    2) Потім латинські слова/фрази (за першою літерою лат алфавіту),
       незалежно від регістру.
    3) Для стабільності додаємо lower() як другорядний критерій.
    """
    stripped = s.strip()
    first = stripped[0].lower() if stripped else ""

    if first in UA_INDEX:
        group = 0
        order = UA_INDEX[first]
    elif first in LAT_INDEX:
        group = 1
        order = LAT_INDEX[first]
    else:
        # якщо раптом починається з цифри/символу
        group = 2
        order = 10**9

    return (group, order, stripped.lower())

def main():
    my_list = [
        "English",       # англ з великої
        "інформація",    # укр з малої
        "android",       # англ з малої
        "Windows",       # англ з великої
        "Добрий день",   # укр з великої
        "матриця",       # укр з малої
        "актова зала",   # укр з малої
        "біоресурси",    # укр з малої
        "єдиний",        # укр з малої є
        "кава",          # укр з малої
        "Інженерія",     # укр з великої І
        "їжа"            # укр з малої ї
    ]

    print("Заданий список:")
    print(my_list)

    sorted_list = sorted(my_list, key=sort_key)

    print("\nВідсортований список:")
    print(sorted_list)

if __name__ == "__main__":
    main()