from datetime import datetime

from handle_input import prompt_positive_int
from menu import get_menu_item, is_valid_code, is_valid_size, show_menu
from payment import process_payment
from receipt import print_receipt
from storage import get_next_order_id, save_order
from table import select_table, show_tables

PAPERBAG_KEY = ("paperbag", "-")


def is_thursday() -> bool:
    """Cek apakah hari ini Kamis (Monday=0, Thursday=3). Kompleksitas: O(1)."""
    return datetime.now().weekday() == 3


def add_to_cart(cart: dict, item: dict, qty: int = 1) -> None:
    """Menambah item menu ke keranjang atau menambah qty jika sudah ada. Kompleksitas: O(1)."""
    if qty <= 0:
        return

    key = (item["code"], item["size"])
    if key in cart:
        cart[key]["qty"] += qty
    else:
        cart[key] = {
            "code": item["code"],
            "name": item["name"],
            "size": item["size"],
            "price": item["price"],
            "qty": qty,
        }


def set_paperbag_qty(cart: dict, config: dict, qty: int) -> None:
    """Mengatur jumlah paperbag secara manual di dalam cart (mulai dari 0). Kompleksitas: O(1)."""
    if qty < 0:
        return

    if qty == 0:
        cart.pop(PAPERBAG_KEY, None)
        return

    cart[PAPERBAG_KEY] = {
        "code": "paperbag",
        "name": "paperbag",
        "size": "-",
        "price": config["paperbag_price"],
        "qty": qty,
    }


def show_cart(cart: dict) -> None:
    """Menampilkan isi keranjang belanja. Kompleksitas: O(k), k = jumlah item unik."""
    if not cart:
        print("\nKeranjang masih kosong.\n")
        return

    print("\n=== KERANJANG BELANJA ===")
    print(f"{'ITEM':<18} | {'UK':<3} | {'QTY':>3} | {'SUBTOTAL':>10}")
    print("-" * 44)

    for item in cart.values():
        subtotal = item["price"] * item["qty"]
        print(
            f"{item['name'].title():<18} | "
            f"{item['size'].upper():<3} | "
            f"{item['qty']:>3} | "
            f"Rp{subtotal:>8,}"
        )
    print()


def calculate_totals(
    cart: dict,
    config: dict,
    apply_thursday_discount: bool | None = None,
) -> dict:
    """Menghitung subtotal (termasuk paperbag), diskon Kamis (L), service charge, pajak, dan total.

    Kompleksitas: O(k), dengan k = jumlah jenis item unik di keranjang.
    """
    if apply_thursday_discount is None:
        apply_thursday_discount = is_thursday()

    subtotal = 0
    large_qty = 0

    for item in cart.values():
        subtotal += item["price"] * item["qty"]
        if item["size"] == "l":
            large_qty += item["qty"]

    discount = (
        large_qty * config["discount_every_thursday"] if apply_thursday_discount else 0
    )

    taxable_amount = max(subtotal - discount, 0)
    service_charge = round(taxable_amount * config["service_charge"])
    tax = round((taxable_amount + service_charge) * config["tax"])
    grand_total = taxable_amount + service_charge + tax

    return {
        "subtotal": subtotal,
        "discount": discount,
        "service_charge": service_charge,
        "tax": tax,
        "grand_total": grand_total,
    }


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
