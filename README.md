# SISTEM MANAJEMEN KETERSEDIAAN PANGAN (SIMKP)

## Deskripsi Proyek
Sistem Manajemen Ketersediaan Pangan (SIMKP) merupakan program sederhana berbasis Python yang dibuat untuk membantu proses pencatatan, pengelolaan, dan pemantauan stok bahan pangan. Proyek ini dikembangkan sebagai penerapan konsep dasar pemrograman dalam menyelesaikan permasalahan pengelolaan persediaan pangan yang masih dilakukan secara manual.

Program ini memungkinkan pengguna untuk mengelola data pangan, memperbarui jumlah stok, serta mengetahui kondisi ketersediaan pangan berdasarkan batas minimum stok yang telah ditentukan. Data disimpan menggunakan file JSON agar informasi tetap tersedia meskipun program telah ditutup.

## Fitur Program
Program SIMKP memiliki tujuh menu utama:

1. **Tambah Data Pangan** – Menambahkan data pangan baru berupa kode, nama, jumlah stok, satuan, dan batas minimum stok.
2. **Tampilkan Data Pangan** – Menampilkan seluruh data pangan beserta status ketersediaannya.
3. **Cari Data Pangan** – Mencari informasi pangan berdasarkan nama atau kode pangan.
4. **Perbarui Stok Pangan** – Menambah atau mengurangi jumlah stok dengan validasi agar stok tidak negatif atau melebihi jumlah yang tersedia.
5. **Hapus Data Pangan** – Menghapus data pangan berdasarkan kode yang dimasukkan.
6. **Laporan Ketersediaan Pangan** – Menampilkan total jenis pangan, total seluruh stok, dan daftar pangan yang mengalami penipisan stok.
7. **Keluar** – Mengakhiri program.

## Konsep Dasar Pemrograman yang Digunakan
Dalam pembuatan program ini, diterapkan beberapa konsep dasar pemrograman Python, yaitu:

- **Variabel:** Menyimpan informasi kode, nama, stok, satuan, dan batas minimum pangan.
- **Dictionary dan Nested Dictionary:** Mengelompokkan serta mengelola data pangan berdasarkan kode sebagai identitas setiap data.
- **Percabangan (If, Elif, Else):** Menentukan proses berdasarkan pilihan pengguna dan kondisi ketersediaan stok.
- **Perulangan (For dan While):** Menjalankan menu utama secara berulang serta memproses seluruh data pangan.
- **Fungsi (Function):** Membagi program menjadi beberapa bagian berdasarkan tugasnya agar kode lebih terstruktur dan mudah dikelola.
- **File Handling dan JSON:** Membaca serta menyimpan data pangan secara permanen menggunakan modul `json` dan `os`.

## Teknologi yang Digunakan
- Bahasa pemrograman: Python
- Library: `json` dan `os`
- Format penyimpanan data: JSON
- Code Editor: Visual Studio Code
- Antarmuka: Command Line / Terminal

## Cara Menjalankan Program
1. Pastikan Python telah terinstal pada komputer.
2. Unduh atau clone repository ini.
3. Buka folder proyek melalui Visual Studio Code atau terminal.
4. Jalankan perintah berikut:

   ```bash
   python "SIMPK(1).py"
   ```

5. Program akan menampilkan menu utama yang dapat dipilih sesuai kebutuhan pengguna.
6. Data yang telah dimasukkan akan tersimpan secara otomatis dalam file `data_pangan.json`.

## Hubungan dengan Makalah Kelompok
Proyek ini merupakan implementasi dari makalah kelompok berjudul **“Sistem Manajemen Ketersediaan Pangan”** pada mata kuliah Dasar Pemrograman, Program Studi D-3 Teknik Informatika.

Pembuatan program didasarkan pada permasalahan pengelolaan persediaan pangan, seperti kesalahan pencatatan, kesulitan mencari data, dan kurangnya pemantauan terhadap stok yang mulai menipis. Melalui program ini, konsep dasar pemrograman Python diterapkan untuk menghasilkan sistem sederhana yang dapat membantu pencatatan dan pemantauan ketersediaan pangan secara lebih terstruktur.

Proyek ini juga memiliki keterkaitan dengan **Sustainable Development Goals (SDGs) Tujuan 2: Tanpa Kelaparan (Zero Hunger)**, khususnya dalam mendukung pengelolaan dan pemantauan ketersediaan pangan.

## Pengembang
**Kelompok 4 – KOM B1'26**
**1. GREGORIUS HOT HASONANGAN PURBA	261712056**
**2. HABIB MAULANA SIREGAR	         261712049**
3. DIORY BRIANA SIREGAR	            261712060
4. BETHANIA DAMAYANTI HUTAGAOL	   261712064
5. LIVEN MARTUA ARITONANG	         261712067
6. NUR ELISABETH LASE	            251712099** 

**Program Studi D-3 Teknik Informatika  
Fakultas Vokasi – Universitas Sumatera Utara  
Tahun 2026**

## Penutup
Program Sistem Manajemen Ketersediaan Pangan diharapkan dapat menjadi sarana penerapan ilmu dasar pemrograman Python sekaligus memberikan solusi sederhana dalam pengelolaan dan pemantauan persediaan pangan.
