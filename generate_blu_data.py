from faker import Faker
import pandas as pd
import random

fake = Faker('id_ID')

def generate_bank_transactions(num_records):
    print(f"Mencetak {num_records} data Transaksi bank digital...")

    transactions = []

    tx_types = {
        "QRIS": ["Merchant F&B", "Minimarket/Retail", "Transportasi"],
        "Top-Up E-Wallet": ["ShopeePay", "GoPay", "OVO", "Dana"],
        "BI-FAST (Transfer)": ["BCA Utama", "Mandiri", "BRI", "BNI"]
    }

    for _ in range(num_records):
        tx_type = random.choices(list(tx_types.keys()), weights=[0.45, 0.35, 0.20])[0]
        destination = random.choice(tx_types[tx_type])

        transactions.append({
            "transaction_id": fake.unique.uuid4()[:8], # ID unik pendek
            "date": fake.date_between(start_date='-30d', end_date='today'),
            "transaction_type": tx_type,
            "destination": destination,
            # Nominal transaksi acak antara Rp 15.000 sampai Rp 1.500.000 (dibulatkan)
            "amount": round(random.uniform(15000, 1500000), -3)
        })

        df = pd.DataFrame(transactions)

        nama_file = "blu_ecosystem_data.csv"
        df.to_csv(nama_file, index=False)
        print(f"✅ Selesai! File '{nama_file}' siap digunakan untuk Dashboard.")
if __name__ == "__main__":
    generate_bank_transactions(2000)