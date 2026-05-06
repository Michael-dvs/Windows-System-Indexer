import os
import csv
import stat
from datetime import datetime

def get_file_metadata(file_path):
    metadata = {}
    try:
        file_stat = os.stat(file_path)
        metadata['File_Name'] = os.path.basename(file_path)
        metadata['Extension'] = os.path.splitext(file_path)[1].lower()
        metadata['File_Path'] = file_path
        metadata['Size_Bytes'] = file_stat.st_size
        metadata['Creation_Time'] = datetime.fromtimestamp(file_stat.st_ctime).strftime('%Y-%m-%d %H:%M:%S')
        metadata['Modification_Time'] = datetime.fromtimestamp(file_stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
        metadata['Access_Time'] = datetime.fromtimestamp(file_stat.st_atime).strftime('%Y-%m-%d %H:%M:%S')
        
        if hasattr(file_stat, 'st_file_attributes'):
            attrs = file_stat.st_file_attributes
            metadata['Is_Hidden'] = bool(attrs & stat.FILE_ATTRIBUTE_HIDDEN)
            metadata['Is_System'] = bool(attrs & stat.FILE_ATTRIBUTE_SYSTEM)
            metadata['Is_ReadOnly'] = bool(attrs & stat.FILE_ATTRIBUTE_READONLY)
        else:
            metadata['Is_Hidden'] = None
            metadata['Is_System'] = None
            metadata['Is_ReadOnly'] = None
    except (PermissionError, FileNotFoundError):
        return None  # Lewati file yang tidak bisa diakses
    except Exception:
        return None
    return metadata

def scrape_to_csv(target_folders, output_csv):
    fieldnames = ['File_Name', 'Extension', 'File_Path', 'Size_Bytes', 
                  'Creation_Time', 'Modification_Time', 'Access_Time', 
                  'Is_Hidden', 'Is_System', 'Is_ReadOnly']
    
    total_success = 0
    print(f"--- Memulai Proses Scraping ---")

    with open(output_csv, mode='w', newline='', encoding='utf-8') as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        
        for folder in target_folders:
            if not os.path.exists(folder):
                print(f"Skipping: {folder} (Folder tidak ditemukan)")
                continue
                
            print(f"Scraping folder: {folder}...")
            folder_count = 0
            
            for root, dirs, files in os.walk(folder):
                for file_name in files:
                    file_path = os.path.join(root, file_name)
                    metadata = get_file_metadata(file_path)
                    
                    if metadata:
                        writer.writerow(metadata)
                        total_success += 1
                        folder_count += 1
                        
                        if total_success % 5000 == 0:
                            print(f"Progres: {total_success} file berhasil dicatat...")
            
            print(f"Selesai di {folder}: {folder_count} file ditemukan.")

    print(f"\n--- Scraping Selesai ---")
    print(f"Total file tersimpan di {output_csv}: {total_success}")

if __name__ == "__main__":
    # 1. Daftar folder statis (Sistem & Program)
    target_dirs = [
        r"C:\Windows",                # Zona Merah [cite: 160]
        r"C:\Program Files",          # Zona Abu-abu [cite: 171]
        r"C:\Program Files (x86)",    # Zona Abu-abu [cite: 171]
        r"C:\ProgramData",            # Zona Abu-abu [cite: 176]
        r"C:\$Recycle.Bin"            # Zona Hijau [cite: 167]
    ]
    
    # 2. Menambahkan folder dinamis untuk setiap user (AppData & Downloads)
    user_base = r"C:\Users"
    if os.path.exists(user_base):
        for user_folder in os.listdir(user_base):
            user_path = os.path.join(user_base, user_folder)
            # Pastikan itu adalah folder user, bukan file
            if os.path.isdir(user_path):
                # Tambahkan AppData dan Downloads ke list target [cite: 165, 169]
                target_dirs.append(os.path.join(user_path, "AppData"))
                target_dirs.append(os.path.join(user_path, "Downloads"))

    OUTPUT_FILE = "windows11_master_dataset.csv"
    scrape_to_csv(target_dirs, OUTPUT_FILE)