from datetime import datetime

from storage import load_orders


def handle_sales_summary() -> None:
    # Menampilkan riwayat transaksi dan rekap penjualan harian.
    today = datetime.now().strftime("%Y-%m-%d")
    date_input = input(
        f"\nMasukkan tanggal (YYYY-MM-DD, kosongkan untuk hari ini {today}): "
    ).strip()
    target_date = date_input if date_input else today

    # Validasi format tanggal sederhana
    try:
        datetime.strptime(target_date, "%Y-%m-%d")
    except ValueError:
        print("Format tanggal tidak valid. Gunakan format YYYY-MM-DD.\n")
        return

    orders = load_orders()
    daily_orders = [
        order for order in orders if order.get("timestamp", "").startswith(target_date)
    ]

    if not daily_orders:
        print(f"\nBelum ada transaksi pada tanggal {target_date}.\n")
        return

    total_revenue = 0
    customer_names: list[str] = []

    print("\n" + "=" * 68)
    print(f"             RIWAYAT TRANSAKSI ({target_date})")
    print("=" * 68)
    print(
        f"{'ID':<7} | {'JAM':<8} | {'PELANGGAN':<14} | "
        f"{'MEJA':<8} | {'METODE':<6} | {'TOTAL':>10}"
    )
    print("-" * 68)

    for order in daily_orders:
        order_id = f"#{order.get('order_id', 0):04d}"
        time_str = order.get("timestamp", "")[-8:]
        customer = order.get("customer_name", "Guest")
        table_label = order["table"].upper() if order.get("table") else "Takeaway"
        method = order.get("payment", {}).get("method", "-").upper()
        grand_total = order.get("totals", {}).get("grand_total", 0)

        total_revenue += grand_total
        customer_names.append(customer)

        print(
            f"{order_id:<7} | {time_str:<8} | {customer:<14} | "
            f"{table_label:<8} | {method:<6} | Rp{grand_total:>8,}"
        )

    print("=" * 68)
    print(f"Jumlah Order   : {len(daily_orders)}")
    print(f"Total Omzet    : Rp{total_revenue:,}")
    print(f"Pelanggan      : {', '.join(customer_names)}")
    print("=" * 68 + "\n")
