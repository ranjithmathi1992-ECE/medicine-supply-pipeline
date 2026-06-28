from faker import Faker
import pandas as pd
import random
from datetime import datetime, timedelta

fake = Faker()
random.seed(42)
Faker.seed(42)

BRANCHES = ["Branch_A", "Branch_B", "Branch_C", "Branch_D"]

CATEGORIES = ["Antibiotic", "Painkiller", "Antidiabetic", "Antihypertensive", "Vitamin", "Antacid", "Antihistamine", "Steroid"]

MEDICINES = {
    "Antibiotic": ["Amoxicillin", "Azithromycin", "Ciprofloxacin", "Doxycycline"],
    "Painkiller": ["Paracetamol", "Ibuprofen", "Diclofenac", "Aspirin"],
    "Antidiabetic": ["Metformin", "Glipizide", "Insulin", "Sitagliptin"],
    "Antihypertensive": ["Amlodipine", "Enalapril", "Losartan", "Atenolol"],
    "Vitamin": ["Vitamin C", "Vitamin D3", "B-Complex", "Folic Acid"],
    "Antacid": ["Omeprazole", "Pantoprazole", "Ranitidine", "Antacid Syrup"],
    "Antihistamine": ["Cetirizine", "Loratadine", "Fexofenadine", "Chlorpheniramine"],
    "Steroid": ["Prednisolone", "Dexamethasone", "Hydrocortisone", "Betamethasone"],
}

SUPPLIERS = ["MedSupply Co", "PharmaDist Ltd", "HealthBridge Inc", "CureMed Traders", "PharmaLink Corp", "BioMed Supplies"]

STATUSES = ["In Stock", "Low Stock", "Out of Stock", "Expired", "Ordered"]

def generate_medicine_data(n=100000):
    records = []
    base_date = datetime(2024, 1, 1)

    for i in range(n):
        category = random.choice(CATEGORIES)
        medicine = random.choice(MEDICINES[category])
        stock_qty = random.randint(0, 1000)
        expiry_days = random.randint(-90, 730)
        expiry_date = (base_date + timedelta(days=expiry_days)).strftime("%Y-%m-%d")
        record_date = (base_date + timedelta(days=random.randint(0, 364))).strftime("%Y-%m-%d")

        if expiry_days < 0:
            status = "Expired"
        elif stock_qty < 20:
            status = "Low Stock"
        elif stock_qty == 0:
            status = "Out of Stock"
        else:
            status = random.choice(["In Stock", "Ordered"])

        records.append({
            "record_id": i + 1,
            "record_date": record_date,
            "medicine_id": f"MED{str(i+1).zfill(6)}",
            "medicine_name": medicine,
            "category": category,
            "branch": random.choice(BRANCHES),
            "supplier": random.choice(SUPPLIERS),
            "stock_qty": stock_qty,
            "reorder_level": random.randint(20, 100),
            "unit_price": round(random.uniform(5.0, 800.0), 2),
            "expiry_date": expiry_date,
            "batch_number": f"BATCH{fake.bothify('??###').upper()}",
            "status": status,
            "warehouse_zone": random.choice(["Zone_A", "Zone_B", "Zone_C"]),
        })

    return pd.DataFrame(records)


if __name__ == "__main__":
    print("Generating 100,000 medicine records...")
    df = generate_medicine_data(100000)
    df.to_csv("medicine_data_100k.csv", index=False)
    print(f"Done! Generated {len(df)} records")
    print(f"Expired medicines: {(df['status'] == 'Expired').sum()}")
    print(f"Low Stock: {(df['status'] == 'Low Stock').sum()}")
