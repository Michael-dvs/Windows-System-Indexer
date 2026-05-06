# Windows System Indexer

Script Python ini dirancang untuk melakukan *scraping* atau mendata file dan folder yang ada di sistem operasi Windows (terutama Windows 11). Script ini akan mengumpulkan metadata file seperti nama, ekstensi, ukuran, waktu pembuatan, modifikasi, akses, serta atribut file (tersembunyi, sistem, read-only). Hasil *scraping* akan disimpan ke dalam sebuah file `.csv` (`windows11_master_dataset.csv`).

## Fitur
- Mendata file dari folder statis penting Windows (seperti `C:\Windows`, `C:\Program Files`, `C:\ProgramData`, dll).
- Secara otomatis mendeteksi semua *user* yang ada di sistem dan mendata folder `AppData` dan `Downloads` milik masing-masing *user*.
- Menyimpan output berupa dataset berformat CSV yang rapi.
- Memiliki fitur *error handling* (melewati file yang *Permission Denied* atau tidak dapat diakses).

## Prasyarat (Jika menjalankan dari source code)
- Python 3.x terinstal.

## Cara Penggunaan (Python Source)
1. Jalankan script menggunakan Python:
   ```bash
   python datset.py
   ```
2. Tunggu proses *scraping* selesai. Proses ini mungkin memakan waktu tergantung pada jumlah file di sistem.
3. Hasilnya akan disimpan di file `windows11_master_dataset.csv` di folder yang sama.

## Cara Menjalankan Tanpa Python (Executable)
Jika Anda sudah memiliki versi `.exe` dari program ini (dibangun menggunakan PyInstaller), Anda bisa langsung menjalankannya tanpa perlu menginstal Python:
1. Klik dua kali pada file `datset.exe`.
2. Jendela *command prompt* (terminal) akan terbuka dan menampilkan proses *scraping*.
3. Setelah selesai, file `windows11_master_dataset.csv` akan muncul di folder yang sama dengan file `.exe` tersebut.

## Build ke Executable (Bagi Developer)
Untuk membuat file `.exe` agar bisa dijalankan di komputer tanpa Python, Anda bisa menggunakan `PyInstaller`:
1. Instal PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Jalankan perintah build:
   ```bash
   pyinstaller --onefile datset.py
   ```
3. File `.exe` yang siap didistribusikan akan berada di dalam folder `dist`.
