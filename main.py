from datetime import datetime

from menu import get_menu_item, is_valid_code, is_valid_size, show_menu
from order import add_to_cart, calculate_totals, set_paperbag_qty, show_cart
from payment import process_payment
from report import handle_sales_summary
from storage import get_next_order_id, load_data, save_order
from table import clear_table, select_table, show_tables


def print_receipt(order_record: dict) -> None:
    # Mencetak struk transaksi ke terminal.
    totals = order_record["totals"]
    payment = order_record["payment"]
    table_label = order_record["table"].upper() if order_record["table"] else "Takeaway"

    print("\n" + "=" * 40)
    print(f"{'IRL COFFEE':^40}")
    print(f"{'Jl. Kramat Raya No. 12, Jakarta':^40}")
    print("=" * 40)
    print(f"Order ID  : #{order_record['order_id']:04d}")
    print(f"Pelanggan : {order_record['customer_name']}")
    print(f"Waktu     : {order_record['timestamp']}")
    print(f"Meja      : {table_label}")
    print("-" * 40)

    for item in order_record["items"]:
        line_total = item["price"] * item["qty"]
        size_label = f" ({item['size'].upper()})" if item["size"] != "-" else ""
        name_line = f"{item['name'].title()}{size_label} x{item['qty']}"
        print(f"{name_line:<27} Rp{line_total:>10,}")

    print("-" * 40)
    print(f"{'Subtotal':<27} Rp{totals['subtotal']:>10,}")
    if totals["discount"] > 0:
        print(f"{'Diskon Kamis (L)':<27}-Rp{totals['discount']:>10,}")
    print(f"{'Service Charge (5%)':<27} Rp{totals['service_charge']:>10,}")
    print(f"{'Tax (5%)':<27} Rp{totals['tax']:>10,}")
    print("=" * 40)
    print(f"{'TOTAL':<27} Rp{totals['grand_total']:>10,}")
    print("")
    print(f"{'Metode Bayar':<27} {payment['method'].upper():>12}")
    print(f"{'Bayar':<27} Rp{payment['amount_paid']:>10,}")
    print(f"{'Kembalian':<27} Rp{payment['change']:>10,}")
    print("=" * 40)
    print("      Terima kasih sudah memesan!")
    print("=" * 40 + "\n")


def prompt_positive_int(message: str, allow_zero: bool = False) -> int:
    # Meminta input angka bulat non-negatif dari user.
    minimum = 0 if allow_zero else 1
    while True:
        raw = input(message).strip()
        if raw.isdigit() and int(raw) >= minimum:
            return int(raw)
        print(f"Input tidak valid. Masukkan angka minimal {minimum}.")


def handle_order(data: dict) -> None:
    # Alur pembuatan pesanan baru hingga pembayaran dan cetak struk.
    cart: dict = {}
    menu = data["menu"]
    tables = data["tables"]
    config = data["config"]

    # 1. Tambah menu ke keranjang
    while True:
        show_menu(menu)
        code = (
            input("Masukkan kode menu (atau 'selesai' / 'b' batal): ").strip().lower()
        )

        if code == "b":
            print("Pesanan dibatalkan.\n")
            return
        if code == "selesai":
            break

        if not is_valid_code(menu, code):
            print(f"Kode '{code}' tidak ada dalam daftar menu.\n")
            continue

        while True:
            size = input("Pilih ukuran (r/l): ").strip().lower()
            if is_valid_size(menu, code, size):
                break
            print("Ukuran tidak tersedia. Pilih 'r' atau 'l'.")

        qty = prompt_positive_int("Jumlah: ")
        item = get_menu_item(menu, code, size)
        add_to_cart(cart, item, qty)
        print(f"Ditambahkan: {item['name'].title()} ({size.upper()}) x{qty}")

    if not cart:
        print("Keranjang kosong, tidak ada pesanan yang diproses.\n")
        return

    # 2. Atur jumlah paperbag secara manual (mulai dari 0)
    paperbag_qty = prompt_positive_int(
        f"Jumlah paperbag (Rp{config['paperbag_price']:,}/pcs, 0 jika tidak pakai): ",
        allow_zero=True,
    )
    set_paperbag_qty(cart, config, paperbag_qty)

    # 3. Memasukkan nama pelanggan
    customer_name = input("Nama pelanggan (kosongkan untuk 'Guest'): ").strip()
    if not customer_name:
        customer_name = "Guest"

    # 4. Pilih meja atau takeaway (belum disimpan ke JSON sebelum bayar)
    selected_table: str | None = None
    while True:
        show_tables(tables)
        table_input = (
            input("Pilih nama meja (kosongkan untuk Takeaway): ").strip().lower()
        )

        if table_input == "":
            break

        table = tables.get(table_input)
        if not table:
            print(f"Meja '{table_input}' tidak ditemukan.")
            continue
        if not table["is_available"]:
            print(f"Meja '{table_input.upper()}' sedang terisi. Pilih meja lain.")
            continue

        selected_table = table_input
        break

    # 5. Ringkasan & perhitungan total
    show_cart(cart)
    totals = calculate_totals(cart, config)
    print(f"Subtotal       : Rp{totals['subtotal']:,}")
    if totals["discount"] > 0:
        print(f"Diskon Kamis L : -Rp{totals['discount']:,}")
    print(f"Service Charge : Rp{totals['service_charge']:,}")
    print(f"Tax            : Rp{totals['tax']:,}")
    print(f"GRAND TOTAL    : Rp{totals['grand_total']:,}")

    # 6. Pembayaran
    payment = process_payment(totals["grand_total"])
    if not payment:
        print("Transaksi dibatalkan.\n")
        return

    # 7. Tandai meja terisi & simpan transaksi
    if selected_table:
        select_table(data, selected_table)

    order_record = {
        "order_id": get_next_order_id(),
        "customer_name": customer_name,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "table": selected_table,
        "items": list(cart.values()),
        "totals": totals,
        "payment": payment,
    }
    save_order(order_record)
    print_receipt(order_record)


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

