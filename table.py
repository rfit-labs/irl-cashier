from storage import save_data


def show_tables(tables: dict) -> None:
    # Menampilkan semua meja dan status ketersediaannya. Kompleksitas: O(n).
    print(f"{'===    DAFTAR MEJA    ===':^32}")
    print(f"{'MEJA':<6} | {'KAPASITAS':<10} | {'STATUS':<10}")
    print("-" * 32)

    for name, info in tables.items():
        status_label = "Kosong" if info["is_available"] else "Terisi"
        print(f"{name.upper():<6} | {info['capacity']:<10} | {status_label:<10}")
    print()


def select_table(data: dict, name: str) -> bool:
    # Memilih meja (ubah is_available ke False) dan simpan. Kompleksitas: O(1).
    table_key = name.strip().lower()
    table = data["tables"].get(table_key)

    if not table or not table["is_available"]:
        return False

    table["is_available"] = False
    save_data(data)
    return True


def clear_table(data: dict, name: str) -> bool:
    # Mengosongkan meja (ubah is_available ke True) dan simpan. Kompleksitas: O(1).
    table_key = name.strip().lower()
    table = data["tables"].get(table_key)

    if not table or table["is_available"]:
        return False

    table["is_available"] = True
    save_data(data)
    return True


def handle_tables(data: dict) -> None:
    # Alur pengelolaan status meja.
    while True:
        show_tables(data["tables"])
        print("1. Kosongkan meja (Clear)")
        print("0. Kembali ke menu utama")

        choice = input("Pilih aksi: ").strip()
        if choice == "0":
            return
        if choice == "1":
            name = input("Masukkan nama meja yang dikosongkan: ").strip().lower()
            if clear_table(data, name):
                print(f"Meja {name.upper()} berhasil dikosongkan.")
            else:
                print(f"Meja '{name}' tidak ditemukan atau sudah dalam keadaan kosong.")
        else:
            print("Pilihan tidak valid.")
