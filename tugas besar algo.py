import csv
import os
from datetime import datetime

USER_FILE = "users.csv"
TRANSAKSI_FILE = "transaksi.csv"

BARANG = {
    "A1": ("Padi", 7000),
    "A2": ("Jagung", 5000),
    "A3": ("Kedelai", 9000),
    "B1": ("Pupuk", 12000),
    "B2": ("Pestisida", 15000)
}

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def init_files():
    if not os.path.exists(USER_FILE):
        with open(USER_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["username", "password", "role"])
        with open(USER_FILE, 'a', newline='') as f:
            csv.writer(f).writerow(["admin", "admin", "admin"])

    if not os.path.exists(TRANSAKSI_FILE):
        with open(TRANSAKSI_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["tanggal", "jenis", "barang", "jumlah", "username"])

def login():
    clear()
    print("<<< LOGIN >>>")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    with open(USER_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["username"] == username and row["password"] == password:
                print(f"Login berhasil sebagai {row['role']}!")
                input("Enter...")
                return row["username"], row["role"]

    print("Username atau password salah!")
    input("Enter...")
    return None, None

def register():
    clear()
    print("<<< REGISTER >>>")
    username = input("Username: ").strip()
    if username == "":
        print("Username tidak boleh kosong.")
        input("Enter...")
        return
    password = input("Password: ").strip()

    with open(USER_FILE, "r") as f:
        for row in csv.DictReader(f):
            if row["username"] == username:
                print("Username sudah terdaftar!")
                input("Enter...")
                return

    role = "user"

    with open(USER_FILE, "a", newline="") as f:
        csv.writer(f).writerow([username, password, role])

    print("Akun berhasil dibuat sebagai user!")
    input("Enter...")

def tampilkan_barang():
    print("\nDAFTAR BARANG (DATA MASTER)")
    print("+" + "-" * 6 + "+" + "-" * 12 + "+" + "-" * 12 + "+")
    print(f"| {'Kode':<4} | {'Nama':<10} | {'Harga/kg':<10} |")
    print("+" + "-" * 6 + "+" + "-" * 12 + "+" + "-" * 12 + "+")
    for kode, (nama, harga) in BARANG.items():
        print(f"| {kode:<4} | {nama:<10} | {f'Rp{harga:,}':<10} |".replace(",", "."))
    print("+" + "-" * 6 + "+" + "-" * 12 + "+" + "-" * 12 + "+")

def tambah_transaksi(username):
    clear()
    print("=== TAMBAH TRANSAKSI PRIBADI ===")
    tanggal = input("Tanggal (YYYY-MM-DD) [kosong = hari ini]: ").strip()
    if tanggal == "":
        tanggal = datetime.now().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(tanggal, "%Y-%m-%d")
        except:
            print("Format tanggal salah.")
            input("Enter...")
            return

    print("\nPilih Jenis Transaksi:")
    print("1. Pemasukan")
    print("2. Pengeluaran")
    jenis_in = input("Jenis (1/2): ").strip()

    if jenis_in == "1":
        jenis = "Pemasukan"
    elif jenis_in == "2":
        jenis = "Pengeluaran"
    else:
        print("Pilihan tidak valid!")
        input("Enter...")
        return

    tampilkan_barang()
    kode = input("\nMasukkan kode barang: ").strip()
    if kode not in BARANG:
        print("Kode barang tidak valid!")
        input("Enter...")
        return

    nama_barang, harga_satuan = BARANG[kode]
    try:
        jumlah_kg = float(input("Jumlah (kg): ").strip())
    except:
        print("Jumlah tidak valid!")
        input("Enter...")
        return

    total_harga = int(jumlah_kg * harga_satuan)

    with open(TRANSAKSI_FILE, 'a', newline='') as f:
        csv.writer(f).writerow([tanggal, jenis, nama_barang, total_harga, username])

    print("\nTransaksi berhasil ditambahkan!")
    print(f"{nama_barang} | {jumlah_kg} kg × Rp{harga_satuan:,} = Rp{total_harga:,}".replace(",", "."))
    input("Enter...")

def lihat_transaksi_user(username):
    clear()
    print(f"=== REKAP TRANSAKSI SAYA ({username}) ===")
    pemasukan = 0
    pengeluaran = 0
    found = False

    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+")
    print(f"| {'No':<3} | {'Tanggal':<10} | {'Jenis':<11} | {'Barang':<12} | {'Jumlah (Rp)':<15} |")
    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+")

    with open(TRANSAKSI_FILE, "r") as f:
        reader = csv.DictReader(f)
        i = 1
        for row in reader:
            if row["username"] == username:
                found = True
                jumlah = int(row['jumlah'])

                print(f"| {i:<3} | {row['tanggal']:<10} | {row['jenis']:<11} | {row['barang']:<12} | {f'Rp{jumlah:,}':<15} |".replace(",", "."))

                if row['jenis'] == "Pemasukan":
                    pemasukan += jumlah
                else:
                    pengeluaran += jumlah
                i += 1

    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+")

    if not found:
        print(f"Tidak ada transaksi.")

    print("\nREKAPITULASI:")
    print(f"Total Pemasukan: Rp{pemasukan:,}".replace(",", "."))
    print(f"Total Pengeluaran: Rp{pengeluaran:,}".replace(",", "."))
    print(f"Keuntungan Bersih: Rp{(pemasukan - pengeluaran):,}".replace(",", "."))
    input("Enter...")

def hapus_transaksi_user(username):
    clear()
    print("=== HAPUS TRANSAKSI SAYA ===")
    with open(TRANSAKSI_FILE, 'r') as f:
        rows = list(csv.DictReader(f))

    eligible = []
    for idx, row in enumerate(rows):
        if row["username"] == username:
            eligible.append((idx, row))

    if not eligible:
        print("Tidak ada transaksi.")
        input("Enter...")
        return

    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+")
    print(f"| {'No':<3} | {'Tanggal':<10} | {'Jenis':<11} | {'Barang':<12} | {'Jumlah (Rp)':<15} |")
    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+")
    for no, (idx, row) in enumerate(eligible, start=1):
        jumlah = int(row['jumlah'])
        print(f"| {no:<3} | {row['tanggal']:<10} | {row['jenis']:<11} | {row['barang']:<12} | {f'Rp{jumlah:,}':<15} |".replace(",", "."))
    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+")

    try:
        pilih = int(input("\nPilih nomor untuk dihapus: ").strip()) - 1
        if not (0 <= pilih < len(eligible)):
            raise Exception()
    except:
        print("Pilihan tidak valid.")
        input("Enter...")
        return

    real_idx = eligible[pilih][0]
    del rows[real_idx]

    with open(TRANSAKSI_FILE, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["tanggal","jenis","barang","jumlah","username"])
        writer.writeheader()
        writer.writerows(rows)

    print("Transaksi berhasil dihapus.")
    input("Enter...")

def admin_lihat_semua_transaksi():
    clear()
    print("=== DAFTAR SEMUA TRANSAKSI ===")

    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+" + "-" * 12 + "+")
    print(f"| {'No':<3} | {'Tanggal':<10} | {'Jenis':<11} | {'Barang':<12} | {'Jumlah (Rp)':<15} | {'User':<10} |")
    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+" + "-" * 12 + "+")

    found = False
    with open(TRANSAKSI_FILE, "r") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            found = True
            jumlah = int(row['jumlah'])
            print(f"| {i:<3} | {row['tanggal']:<10} | {row['jenis']:<11} | {row['barang']:<12} | {f'Rp{jumlah:,}':<15} | {row['username']:<10} |".replace(",", "."))

    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+" + "-" * 12 + "+")

    if not found:
        print("Belum ada transaksi.")

    input("Enter...")

def admin_statistik_global():
    clear()
    print("<<< STATISTIK GLOBAL >>>")
    pemasukan = 0
    pengeluaran = 0
    count_per_barang = {}
    count_transaksi = 0

    with open(TRANSAKSI_FILE, "r") as f:
        for row in csv.DictReader(f):
            count_transaksi += 1
            jumlah = int(row["jumlah"])
            if row["jenis"] == "Pemasukan":
                pemasukan += jumlah
            else:
                pengeluaran += jumlah
            count_per_barang[row["barang"]] = count_per_barang.get(row["barang"], 0) + 1

    print(f"Jumlah Total Transaksi: {count_transaksi}")
    print(f"Total Pemasukan: Rp{pemasukan:,}".replace(",", "."))
    print(f"Total Pengeluaran: Rp{pengeluaran:,}".replace(",", "."))
    print(f"Keuntungan Bersih: Rp{(pemasukan - pengeluaran):,}".replace(",", "."))
    if count_per_barang:
        terbanyak = max(count_per_barang, key=count_per_barang.get)
        print(f"Barang paling sering dicatat: {terbanyak} ({count_per_barang[terbanyak]} kali)")

    input("Enter...")

def admin_manage_transaksi(action):
    clear()
    print(f"<<< {action.upper()} TRANSAKSI >>>")

    with open(TRANSAKSI_FILE, "r") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        print("Tidak ada transaksi.")
        input("Enter...")
        return

    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+" + "-" * 12 + "+")
    print(f"| {'No':<3} | {'Tanggal':<10} | {'Jenis':<11} | {'Barang':<12} | {'Jumlah (Rp)':<15} | {'User':<10} |")
    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+" + "-" * 12 + "+")
    for i, row in enumerate(rows, start=1):
        jumlah = int(row['jumlah'])
        print(f"| {i:<3} | {row['tanggal']:<10} | {row['jenis']:<11} | {row['barang']:<12} | {f'Rp{jumlah:,}':<15} | {row['username']:<10} |".replace(",", "."))
    print("+" + "-" * 5 + "+" + "-" * 12 + "+" + "-" * 13 + "+" + "-" * 14 + "+" + "-" * 17 + "+" + "-" * 12 + "+")

    try:
        pilih = int(input(f"\nPilih nomor transaksi untuk di{action}: ").strip()) - 1
        if not (0 <= pilih < len(rows)):
            raise Exception()
    except:
        print("Pilihan tidak valid.")
        input("Enter...")
        return

    if action == "hapus":
        del rows[pilih]
        print("Transaksi berhasil dihapus admin.")

    elif action == "edit":
        row = rows[pilih]
        print(f"\nEdit Transaksi No.{pilih+1} - {row['barang']}")

        new_tanggal = input(f"Tanggal [{row['tanggal']}]: ").strip()
        if new_tanggal != "":
            try:
                datetime.strptime(new_tanggal, "%Y-%m-%d")
                row['tanggal'] = new_tanggal
            except:
                print("Format tanggal salah.")

        print("1 = Pemasukan, 2 = Pengeluaran")
        jenis_in = input("Jenis baru (1/2) [enter=skip]: ").strip()
        if jenis_in == "1":
            row['jenis'] = "Pemasukan"
        elif jenis_in == "2":
            row['jenis'] = "Pengeluaran"

        tampilkan_barang()
        kode = input("Kode barang baru [enter=skip]: ").strip()
        if kode != "":
            if kode in BARANG:
                nama_barang, harga_satuan = BARANG[kode]
                row['barang'] = nama_barang
                try:
                    jumlah_kg = float(input("Jumlah (kg): ").strip())
                    row['jumlah'] = str(int(jumlah_kg * harga_satuan))
                except:
                    print("Jumlah tidak valid.")
            else:
                print("Kode tidak ditemukan.")

        rows[pilih] = row
        print("Transaksi berhasil diubah.")

    with open(TRANSAKSI_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["tanggal","jenis","barang","jumlah","username"])
        writer.writeheader()
        writer.writerows(rows)

    input("Enter...")

def admin_manage_user(action, current_admin=None):
    clear()
    print(f"<<< {action.upper()} USER >>>")

    with open(USER_FILE, "r") as f:
        rows = list(csv.DictReader(f))

    print("+" + "-" * 5 + "+" + "-" * 17 + "+" + "-" * 10 + "+")
    print(f"| {'No':<3} | {'Username':<15} | {'Role':<8} |")
    print("+" + "-" * 5 + "+" + "-" * 17 + "+" + "-" * 10 + "+")
    for i, row in enumerate(rows, start=1):
        print(f"| {i:<3} | {row['username']:<15} | {row['role']:<8} |")
    print("+" + "-" * 5 + "+" + "-" * 17 + "+" + "-" * 10 + "+")

    try:
        pilih = int(input(f"\nPilih user yang ingin di{action}: ").strip()) - 1
        if not (0 <= pilih < len(rows)):
            raise Exception()
    except:
        print("Pilihan tidak valid.")
        input("Enter...")
        return

    target_user = rows[pilih]["username"]

    if action == "hapus":
        if target_user == current_admin:
            print("Tidak bisa hapus admin yang sedang login.")
            input("Enter...")
            return

        admin_count = sum(1 for r in rows if r["role"] == "admin")
        if rows[pilih]["role"] == "admin" and admin_count <= 1:
            print("Tidak bisa hapus admin terakhir.")
            input("Enter...")
            return

        del rows[pilih]

        with open(TRANSAKSI_FILE, "r") as f:
            transaksi = [r for r in csv.DictReader(f) if r["username"] != target_user]

        with open(TRANSAKSI_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["tanggal","jenis","barang","jumlah","username"])
            writer.writeheader()
            writer.writerows(transaksi)

        print(f"User {target_user} berhasil dihapus.")

    elif action == "lihat":
        input("Enter...")
        return

    with open(USER_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["username","password","role"])
        writer.writeheader()
        writer.writerows(rows)

    input("Enter...")

def admin_manage_barang(action):
    clear()
    print(f"<<< {action.upper()} DATA MASTER BARANG >>>")
    tampilkan_barang()

    if action == "tambah":
        kode = input("\nKode barang: ").strip()
        if kode == "" or kode in BARANG:
            print("Kode kosong atau sudah ada.")
            input("Enter...")
            return
        nama = input("Nama barang: ").strip()
        try:
            harga = int(input("Harga per kg: ").strip())
        except:
            print("Harga tidak valid.")
            input("Enter...")
            return
        BARANG[kode] = (nama, harga)
        print("Barang ditambahkan.")

    elif action == "edit harga":
        kode = input("\nKode barang: ").strip()
        if kode not in BARANG:
            print("Kode tidak ditemukan.")
            input("Enter...")
            return
        nama, harga = BARANG[kode]
        try:
            harga_baru = int(input("Harga baru: ").strip())
            BARANG[kode] = (nama, harga_baru)
            print("Harga diperbarui.")
        except:
            print("Harga tidak valid.")

    elif action == "hapus":
        kode = input("\nKode barang: ").strip()
        if kode not in BARANG:
            print("Kode tidak ditemukan.")
            input("Enter...")
            return
        del BARANG[kode]
        print("Barang dihapus.")

    input("Enter...")

def menu_user(username):
    while True:
        clear()
        print(f"=== AGROCASH | USER ===")
        print("1. Tambah Transaksi")
        print("2. Lihat Transaksi Saya")
        print("3. Hapus Transaksi Saya")
        print("4. Lihat Daftar Barang")
        print("5. Logout")
        pilihan = input("Pilih: ").strip()
        if pilihan == "1":
            tambah_transaksi(username)
        elif pilihan == "2":
            lihat_transaksi_user(username)
        elif pilihan == "3":
            hapus_transaksi_user(username)
        elif pilihan == "4":
            clear()
            tampilkan_barang()
            input("Enter...")
        elif pilihan == "5":
            return
        else:
            print("Pilihan tidak valid.")
            input("Enter...")

def menu_admin(username):
    while True:
        clear()
        print(f"=== AGROCASH | ADMIN ===")
        print("1. Lihat Semua Transaksi")
        print("2. Statistik Global")
        print("3. Edit Transaksi")
        print("4. Hapus Transaksi")
        print("5. Lihat Semua User")
        print("6. Hapus User")
        print("7. Tambah Barang")
        print("8. Edit Harga Barang")
        print("9. Hapus Barang")
        print("10. Logout")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            admin_lihat_semua_transaksi()
        elif pilihan == "2":
            admin_statistik_global()
        elif pilihan == "3":
            admin_manage_transaksi("edit")
        elif pilihan == "4":
            admin_manage_transaksi("hapus")
        elif pilihan == "5":
            admin_manage_user("lihat")
        elif pilihan == "6":
            admin_manage_user("hapus", username)
        elif pilihan == "7":
            admin_manage_barang("tambah")
        elif pilihan == "8":
            admin_manage_barang("edit harga")
        elif pilihan == "9":
            admin_manage_barang("hapus")
        elif pilihan == "10":
            return
        else:
            print("Pilihan tidak valid.")
            input("Enter...")

def menu_awal():
    while True:
        clear()
        print("<<< AGROCASH >>>")
        print("1. Login")
        print("2. Register")
        print("3. Keluar")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            username, role = login()
            if username and role:
                if role == "admin":
                    menu_admin(username)
                else:
                    menu_user(username) 
        elif pilihan == "2":
            register()
        elif pilihan == "3":
            clear()
            print("Terima kasih.")
            break
        else:
            print("Pilihan tidak valid.")
            input("Enter...")

if __name__ == "__main__":
    init_files()
    menu_awal()
