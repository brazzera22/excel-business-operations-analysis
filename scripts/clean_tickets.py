import pandas as pd

# 1. Baca data mentah
df = pd.read_csv("customer_support_tickets.csv")
print(f"Baris awal: {len(df)}")

# 2. Hapus duplikat
df = df.drop_duplicates()

# 3. Rapikan spasi berlebih di semua kolom teks
text_cols = df.select_dtypes(include=["object"]).columns
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()

# 4. Kembalikan nilai 'nan' hasil konversi string menjadi kosong
df = df.replace("nan", "")

# 5. Simpan hasil cleaning
output_path = "clean_support_tickets.csv"
df.to_csv(output_path, index=False)
print(f"Baris akhir setelah cleaning: {len(df)}")
print(f"Data bersih disimpan sebagai: {output_path}")
