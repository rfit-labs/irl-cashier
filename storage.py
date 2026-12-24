import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "datas" / "data.json"
ORDERS_FILE = BASE_DIR / "datas" / "order_history.json"


def load_data() -> dict:
    """Membaca master data dari data.json ke memori (O(n))."""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_orders() -> list[dict]:
    """Membaca seluruh riwayat transaksi dari orders.json (O(n))."""
    if not ORDERS_FILE.exists():
        return []

    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    """Menyimpan perubahan state ke data.json."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def get_next_order_id() -> int:
    """Mengambil order_id berikutnya secara increment dari orders.json."""
    orders = load_orders()

    if not orders:
        return 1

    return orders[-1].get("order_id", len(orders)) + 1


def save_order(order_record: dict) -> None:
    """Menambahkan riwayat transaksi ke data/order_history.json."""
    orders = load_orders()
    orders.append(order_record)
    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump(orders, f, indent=2)
