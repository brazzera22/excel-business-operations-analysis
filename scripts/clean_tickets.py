import pandas as pd

# 1. Baca data mentah
df = pd.read_csv("data/customer_support_tickets.csv")
print(f"Baris awal: {len(df)}")

# 2. Hapus duplikat berdasarkan semua kolom
df = df.drop_duplicates()

# 3. Rapikan spasi berlebih di semua kolom bertipe teks
text_cols = df.select_dtypes(include=["object"]).columns
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()

# 4. Pastikan nilai 'nan' hasil konversi string dikembalikan menjadi kosong atau label rapi
df = df.replace("nan", "")

# 5. Simpan data bersih ke CSV baru
output_path = "data/clean_support_tickets.csv"
df.to_csv(output_path, index=False)
print(f"Baris akhir setelah cleaning: {len(df)}")
print(f"Data bersih berhasil disimpan ke: {output_path}")
