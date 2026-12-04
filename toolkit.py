# %% [markdown]
# # Praktikum Pekan IX: Berkas, Galat, Modul
# **Nama:** Desi Novianti  
#
# **NIM:** 4332611003  
#
# **Kelas:** 1A-Malam

import hashlib
import os.path

PORT_BAHAYA = [21, 23, 3389]
BERKAS_PORT = "ports.txt"


def cek_port(p):
    if p in PORT_BAHAYA:
        return "berisiko"
    return "aman"

# %% [markdown]
# Soal 3: muat data dari berkas, tangani berkas yang tidak ada
def muat(nama):
    ports = []
    try:
        with open(nama) as f:
            for baris in f:
                baris = baris.strip()
                if baris:
                    ports.append(int(baris))
    except FileNotFoundError:
        print(nama, "tidak ada, mulai dengan data kosong.")
    except ValueError:
        print(nama, "berisi baris yang bukan angka, data dikosongkan.")
        return []
    return ports


def menu_cek_port(ports):
    if not ports:
        print("Belum ada port untuk dicek.")
        return
    for p in ports:
        print(p, cek_port(p))


def menu_hash():
    t = input("Teks: ")
    print(hashlib.sha256(t.encode()).hexdigest()[:16])


def hash_berkas(nama):
    h = hashlib.sha256()
    with open(nama, "rb") as f:
        for blok in iter(lambda: f.read(4096), b""):
            h.update(blok)
    return h.hexdigest()

# %% [markdown]
# Soal 1: cek integritas berkas 
def menu_integritas():
    nama = input("Nama berkas: ").strip()
    try:
        hash_baru = hash_berkas(nama)
    except FileNotFoundError:
        print("Berkas", nama, "tidak ditemukan.")
        return

    baseline = "baseline-" + nama
    if not os.path.exists(baseline):
        with open(baseline, "w") as f:
            f.write(hash_baru)
        print("Baseline disimpan ke", baseline)
        return

    with open(baseline) as f:
        hash_lama = f.read().strip()
    if hash_baru == hash_lama:
        print("AMAN:", nama, "tidak berubah.")
    else:
        print("PERINGATAN:", nama, "BERUBAH dari baseline!")


def main():
    ports = muat(BERKAS_PORT)
    while True:
        pilih = input("Pilih [1/2/3/0]: ").strip()
        if pilih == "1":
            menu_cek_port(ports)
        elif pilih == "2":
            menu_hash()
        elif pilih == "3":
            menu_integritas()
        elif pilih == "0":
            break
        else:
            print("Pilihan", pilih, "tidak dikenal.")


if __name__ == "__main__":
    main()
