from order import handle_order
from report import handle_sales_summary
from storage import load_data
from table import handle_tables


def main() -> None:
    data = load_data()

    while True:
        print("=== KOPI CASHIER ===")
        print("1. Buat Order Baru")
        print("2. Kelola Meja")
        print("3. Riwayat & Rekap Penjualan Harian")
        print("0. Keluar")

        choice = input("Pilih menu: ").strip()
        if choice == "1":
            handle_order(data)
        elif choice == "2":
            handle_tables(data)
        elif choice == "3":
            handle_sales_summary()
        elif choice == "0":
            print("Program selesai. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.\n")


if __name__ == "__main__":
    main()

