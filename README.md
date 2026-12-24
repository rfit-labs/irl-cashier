# Sistem Kasir Penjualan — Coffee IRuL

Aplikasi kasir berbasis terminal untuk **Coffee Shop** yang mendukung layanan:

- **Dine In** (dengan manajemen status meja)
- **Takeaway**

---

## 1. Data Master

### Menu Kopi

_(Harga dalam ribuan Rupiah)_

| Menu                              | Regular (R) | Large (L) |
| :-------------------------------- | :---------: | :-------: |
| Americano                         |  Rp15.000   | Rp20.000  |
| Long Black                        |  Rp16.000   | Rp21.000  |
| Caffè Latte                       |  Rp20.000   | Rp25.000  |
| Cappuccino                        |  Rp20.000   | Rp25.000  |
| Flat White                        |  Rp22.000   | Rp27.000  |
| Brown Sugar (Kopi Susu Gula Aren) |  Rp18.000   | Rp22.000  |
| Milk Coffee (Kopi Susu Klasik)    |  Rp18.000   | Rp23.000  |
| Butterscotch                      |  Rp22.000   | Rp27.000  |
| Caramel Macchiato                 |  Rp24.000   | Rp29.000  |
| Vanilla Latte                     |  Rp22.000   | Rp27.000  |
| Hazelnut Latte                    |  Rp22.000   | Rp27.000  |
| Salted Caramel Latte              |  Rp24.000   | Rp29.000  |

### Daftar Meja

|  Kapasitas  | Nomor Meja         |
| :---------: | :----------------- |
| **2 Kursi** | D1, D2, D3, D4, D5 |
| **4 Kursi** | E1, E2, E3, E4     |

> **Alur Meja Kosong:** Waitress menginformasikan ke kasir _"meja ____ sudah kosong"_, lalu kasir memperbarui status meja menjadi tersedia (`is_available = true`).

---

## 2. Aturan Bisnis (Promo & Pajak)

### Diskon

- **Promo Hari Kamis (Otomatis):** Setiap hari Kamis, semua menu ukuran **Large (L)** mendapatkan potongan **Rp2.000** per item.

### Pajak

- **Pajak (Tax):** $5\%$ dihitung dari total belanja setelah diskon.

---

## 3. Alur Kasir

### Alur Pesanan

1. Input menu, ukuran (`R` / `L`), jumlah (`qty`), dan add-ons _(opsional)_.
2. Input nama pelanggan.
3. Pilih tipe pesanan: **Takeaway** atau **Dine In** (jika Dine In, pilih nomor meja yang tersedia).
4. Kalkulasi harga (subtotal, diskon otomatis hari Kamis jika berlaku, dan pajak).
5. Pilih metode pembayaran (**QRIS** atau **Tunai**).
6. Proses pembayaran dan konfirmasi.
7. Simpan transaksi & cetak struk.

---

## 4. Skema Data Pesanan

Berikut spesifikasi data untuk setiap transaksi yang dicatat:

| Field            | Tipe Data          | Keterangan                                               |
| :--------------- | :----------------- | :------------------------------------------------------- |
| `order_id`       | `int`              | ID otomatis (increment)                                  |
| `time_order`     | `str` (`datetime`) | Waktu transaksi (`DD/MM/YYYY HH:MM`)                     |
| `customer_name`  | `str`              | Nama pelanggan                                           |
| `dine_in`        | `bool`             | `true` untuk Dine In, `false` untuk Takeaway             |
| `table`          | `str \| null`      | Nomor meja (jika Dine In)                                |
| `items`          | `list[dict]`       | Daftar item (`name`, `size`, `price`, `qty`, `subtotal`) |
| `discount`       | `int`              | Total potongan diskon                                    |
| `tax_rate`       | `float`            | Tarif pajak (`0.04` / $4\%$)                             |
| `grand_total`    | `int`              | Total akhir yang harus dibayar                           |
| `payment_method` | `str`              | `tunai` atau `qris`                                      |
| `amount_paid`    | `int`              | Uang yang dibayarkan konsumen                            |
| `change`         | `int`              | Uang kembalian                                           |

### Struktur Data (JSON)

```json
{
  "order_id": 1,
  "timestamp": "2026-12-24 14:33:51",
  "customer_name": "Budi Santoso",
  "table": "D2",
  "items": [
    {
      "code": "ao",
      "name": "americano",
      "size": "l",
      "price": 20000,
      "qty": 2
    },
    {
      "code": "paperbag",
      "name": "paperbag",
      "size": "-",
      "price": 2000,
      "qty": 1
    }
  ],
  "totals": {
    "subtotal": 42000,
    "discount": 4000,
    "service_charge": 1900,
    "tax": 1995,
    "grand_total": 41895
  },
  "payment": {
    "method": "qris",
    "amount_paid": 41895,
    "change": 0
  }
}
```

---

## 5. Output Struk

```text
========================================
               IRL COFFEE
    Jl. Kramat Raya No. 12, Jakarta
========================================
Order ID  : #0006
Pelanggan : Danang
Waktu     : 2026-12-24 16:27:21
Meja      : E3
----------------------------------------
Brown Sugar (L) x2          Rp    44,000
Flat White (L) x1           Rp    27,000
Brown Sugar (R) x1          Rp    18,000
----------------------------------------
Subtotal                    Rp    89,000
Diskon Kamis (L)           -Rp     6,000
Service Charge (5%)         Rp     4,150
Tax (5%)                    Rp     4,358
========================================
TOTAL                       Rp    91,508

Metode Bayar                        CASH
Bayar                       Rp   100,000
Kembalian                   Rp     8,492
========================================
      Terima kasih sudah memesan!
========================================
```
