def show_menu(menu: dict) -> None:
    # Menampilkan semua daftar menu ke terminal. Kompleksitas: O(n).
    print(f"{'===    DAFTAR MENU    ===': ^65}")
    print(f"{'KODE':<5} | {'NAMA':<25} | {'R':>10} | {'L':>10}")
    print("=" * 65)

    for code, item in menu.items():
        prices = item["prices"]
        print(
            f"{code:<5} | "
            f"{item['name'].title():<25} | "
            f"Rp{prices['r']:>10,} | "
            f"Rp{prices['l']:>10,}"
        )
    print()


def is_valid_code(menu: dict, code: str) -> bool:
    # Validasi apakah kode menu ada. Kompleksitas: O(1).
    return code.strip().lower() in menu


def is_valid_size(menu: dict, code: str, size: str) -> bool:
    # Validasi apakah ukuran tersedia untuk menu tersebut. Kompleksitas: O(1).
    item = menu.get(code.strip().lower())
    if not item:
        return False
    return size.strip().lower() in item["prices"]


def get_menu_item(menu: dict, code: str, size: str) -> dict | None:
    # Mengambil detail item & harga berdasarkan kode dan ukuran. Kompleksitas: O(1).
    code_key = code.strip().lower()
    size_key = size.strip().lower()

    item = menu.get(code_key)
    if not item:
        return None

    price = item["prices"].get(size_key)
    if price is None:
        return None

    return {
        "code": code_key,
        "name": item["name"],
        "size": size_key,
        "price": price,
    }

