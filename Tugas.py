import pandas as pd

print("=" * 70)
print("TUGAS PEMDAS - IMPLEMENTASI LOOP FOR DAN LAMBDA FUNCTION")
print("NAMA: Bintang Prial | NRP: 152024137 | KELAS: DD")
print("=" * 70)

# Data awal karyawan
data = {'Nama': ['John', 'Jane', 'Bob', 'Alice'],
        'Usia': [25, 35, 30, 28],
        'Gaji': [50000, 60000, 70000, 55000]}

df = pd.DataFrame(data)

print("\n📊 DATA AWAL KARYAWAN:")
print("-" * 40)
print(df.to_string(index=False))

# ============================================
# PERTANYAAN 1: Peningkatan gaji 5% menggunakan loop for dan lambda
# ============================================
print("\n" + "=" * 70)
print("1️⃣ PENINGKATAN GAJI 5% UNTUK SEMUA KARYAWAN")
print("=" * 70)

# Fungsi lambda untuk menambah 5%
tambah_5_persen = lambda gaji: gaji * 1.05

print("\n🔹 Proses perhitungan kenaikan 5%:")
for i in range(len(df)):
    gaji_lama = df.at[i, 'Gaji']
    gaji_baru = tambah_5_persen(gaji_lama)
    df.at[i, 'Gaji'] = gaji_baru
    print(f"   {df.at[i, 'Nama']}: Rp {gaji_lama:,.2f} → Rp {gaji_baru:,.2f}")

print("\n✅ Hasil setelah kenaikan 5%:")
print(df.to_string(index=False))

# ============================================
# PERTANYAAN 2: Ringkasan perubahan
# ============================================
print("\n" + "=" * 70)
print("2️⃣ RINGKASAN PERUBAHAN (Setelah +5%)")
print("=" * 70)

# Simpan data awal untuk perbandingan
data_awal = pd.DataFrame(data)
total_gaji_awal = data_awal['Gaji'].sum()
total_gaji_setelah_5 = df['Gaji'].sum()

print(f"\n📈 Statistik:")
print(f"   • Jumlah karyawan          : {len(df)} orang")
print(f"   • Total gaji awal         : Rp {total_gaji_awal:,.2f}")
print(f"   • Total gaji setelah +5%  : Rp {total_gaji_setelah_5:,.2f}")
print(f"   • Kenaikan total          : Rp {total_gaji_setelah_5 - total_gaji_awal:,.2f}")
print(f"   • Rata-rata gaji baru     : Rp {df['Gaji'].mean():,.2f}")

# ============================================
# PERTANYAAN 3: Tambahan 2% untuk usia > 30 tahun
# ============================================
print("\n" + "=" * 70)
print("3️⃣ TAMBAHAN 2% UNTUK KARYAWAN USIA > 30 TAHUN")
print("=" * 70)

# Fungsi lambda untuk menambah 2%
tambah_2_persen = lambda gaji: gaji * 1.02

print("\n🔍 Evaluasi karyawan berdasarkan usia:")
for i in range(len(df)):
    nama = df.at[i, 'Nama']
    usia = df.at[i, 'Usia']
    
    if usia > 30:
        gaji_sebelum = df.at[i, 'Gaji']
        df.at[i, 'Gaji'] = tambah_2_persen(gaji_sebelum)
        print(f"   ✓ {nama} (Usia {usia}): Rp {gaji_sebelum:,.2f} → Rp {df.at[i, 'Gaji']:,.2f}")
    else:
        print(f"   • {nama} (Usia {usia}): Tidak memenuhi syarat usia > 30")

# ============================================
# PERTANYAAN 4: Ringkasan final
# ============================================
print("\n" + "=" * 70)
print("4️⃣ HASIL FINAL DAN RINGKASAN LENGKAP")
print("=" * 70)

print("\n🎯 DATA FINAL SETELAH SEMUA PENINGKATAN:")
print("-" * 50)
print(df.to_string(index=False))

print("\n📋 PERBANDINGAN DETAIL SETIAP KARYAWAN:")
print("-" * 50)

for i in range(len(df)):
    nama = df.at[i, 'Nama']
    usia = df.at[i, 'Usia']
    gaji_awal = data_awal.at[i, 'Gaji']
    gaji_final = df.at[i, 'Gaji']
    total_kenaikan = gaji_final - gaji_awal
    persentase_total = (total_kenaikan / gaji_awal) * 100
    
    if usia > 30:
        keterangan = "(+5% dasar +2% tambahan)"
        kenaikan_detail = "7.1%"
    else:
        keterangan = "(+5% saja)"
        kenaikan_detail = "5.0%"
    
    print(f"\n👤 {nama}:")
    print(f"   ├─ Usia           : {usia} tahun")
    print(f"   ├─ Gaji awal      : Rp {gaji_awal:,.2f}")
    print(f"   ├─ Gaji final     : Rp {gaji_final:,.2f}")
    print(f"   ├─ Total kenaikan : Rp {total_kenaikan:,.2f}")
    print(f"   ├─ Persentase     : {persentase_total:.2f}%")
    print(f"   └─ Keterangan     : {keterangan}")

print("\n" + "=" * 50)
print("📊 STATISTIK KESELURUHAN PERUSAHAAN:")
print("=" * 50)

total_gaji_final = df['Gaji'].sum()
total_kenaikan_keseluruhan = total_gaji_final - total_gaji_awal
persentase_total_keseluruhan = (total_kenaikan_keseluruhan / total_gaji_awal) * 100

print(f"\n💰 Total gaji awal seluruh karyawan   : Rp {total_gaji_awal:,.2f}")
print(f"💰 Total gaji final seluruh karyawan  : Rp {total_gaji_final:,.2f}")
print(f"📈 Total kenaikan gaji perusahaan     : Rp {total_kenaikan_keseluruhan:,.2f}")
print(f"📊 Persentase kenaikan total          : {persentase_total_keseluruhan:.2f}%")

print("\n" + "=" * 70)
print("✅ TUGAS SELESAI DENGAN SUKSES")
print("✅ Telah mengimplementasikan:")
print("   - Loop for untuk iterasi data")
print("   - Fungsi lambda untuk kalkulasi")
print("   - Kondisional if untuk evaluasi")
print("=" * 70)