# Toolkit RKS

Program CLI pemeriksa port dan integritas berkas (RKS101 Algoritma dan Pemrograman, Pekan X).

## Fitur
1. Cek port: menandai port berisiko (21, 23, 3389) dari `ports.txt`
2. Hash teks: SHA-256 (16 karakter pertama)
3. Cek integritas berkas: simpan baseline hash, lalu bandingkan pada pengecekan berikutnya
0. Keluar

## Cara menjalankan
python toolkit.py

Letakkan `ports.txt` (satu port per baris) di folder yang sama.
Jika berkas tidak ada, program mulai dengan data kosong.
Dibuat untuk tugas Pekan X RKS101.
