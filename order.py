from datetime import datetime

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
