def pay_cash(total: int) -> dict | None:
    # Memproses pembayaran tunai dan menghitung kembalian. Kompleksitas: O(1).
    print(f"\nTotal yang harus dibayar: Rp{total:,}")

    while True:
        raw = (
            input("Masukkan jumlah uang tunai (atau 'b' untuk batal): ").strip().lower()
        )
        if raw == "b":
            return None

        if not raw.isdigit():
            print("Input tidak valid. Masukkan angka tanpa titik/koma.\n")
            continue

        paid = int(raw)
        if paid < total:
            print(f"Uang kurang Rp{total - paid:,}. Silakan masukkan ulang.\n")
            continue

        change = paid - total
        return {
            "method": "cash",
            "amount_paid": paid,
            "change": change,
        }


def pay_qris(total: int) -> dict | None:
    # Memproses pembayaran QRIS lewat konfirmasi manual kasir. Kompleksitas: O(1).
    print("\n=== PEMBAYARAN QRIS ===")
    print(f"Total yang harus dibayar: Rp{total:,}")
    print("Silakan arahkan pelanggan untuk scan kode QRIS.")

    while True:
        confirm = input("Apakah pembayaran QRIS sudah masuk? (y/n): ").strip().lower()
        if confirm == "y":
            return {
                "method": "qris",
                "amount_paid": total,
                "change": 0,
            }
        if confirm == "n":
            print("Pembayaran QRIS belum dikonfirmasi / dibatalkan.\n")
            return None
        print("Pilihan tidak valid. Ketik 'y' atau 'n'.\n")


def process_payment(total: int) -> dict | None:
    # Menampilkan pilihan metode pembayaran dan menjalankan prosesnya.
    if total <= 0:
        return None

    while True:
        print("\n=== METODE PEMBAYARAN ===")
        print("1. Cash")
        print("2. QRIS")
        print("0. Batal")

        choice = input("Pilih metode pembayaran: ").strip()
        if choice == "1":
            return pay_cash(total)
        if choice == "2":
            return pay_qris(total)
        if choice == "0":
            return None
        print("Pilihan tidak valid. Pilih 1, 2, atau 0.")
