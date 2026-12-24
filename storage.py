import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "datas" / "data.json"
ORDERS_FILE = BASE_DIR / "datas" / "order_history.json"


def load_data() -> dict:
    """Membaca master data dari data.json ke memori (O(n))."""
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data: dict) -> None:
    """Menyimpan perubahan state ke data.json."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def get_next_order_id() -> int:
    """Mengambil order_id berikutnya secara increment dari orders.json."""
    if not ORDERS_FILE.exists():
        return 1

    with open(ORDERS_FILE, "r", encoding="utf-8") as f:
        orders = json.load(f)

    if not orders:
        return 1

    return orders[-1].get("order_id", len(orders)) + 1


def save_order(order_record: dict) -> None:
    """Menambahkan riwayat transaksi ke data/order_history.json."""
    if ORDERS_FILE.exists():
        with open(ORDERS_FILE, "r", encoding="utf-8") as f:
            order_history = json.load(f)
    else:
        order_history = []

    order_history.append(order_record)

    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump(order_history, f, indent=2)
