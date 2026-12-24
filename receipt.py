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
