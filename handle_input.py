def prompt_positive_int(message: str, allow_zero: bool = False) -> int:
    # Meminta input angka bulat non-negatif dari user.
    minimum = 0 if allow_zero else 1
    while True:
        raw = input(message).strip()
        if raw.isdigit() and int(raw) >= minimum:
            return int(raw)
        print(f"Input tidak valid. Masukkan angka minimal {minimum}.")
