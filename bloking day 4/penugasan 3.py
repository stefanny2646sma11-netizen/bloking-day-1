import tkinter as tk
from tkinter import messagebox

def simpan_data():
    data = {
        "Nama": entry_nama.get(),
        "Tanggal Lahir": entry_tgl.get(),
        "Asal Sekolah": entry_asal.get(),
        "NISN": entry_nisn.get(),
        "Nama Ayah": entry_ayah.get(),
        "Nama Ibu": entry_ibu.get(),
        "No HP": entry_hp.get(),
        "Alamat": text_alamat.get("1.0", tk.END).strip()
    }

    messagebox.showinfo("Sukses", "Data berhasil disimpan!")
    print("=== DATA SISWA ===")
    for key, value in data.items():
        print(f"{key}: {value}")

def hapus_data():
    entry_nama.delete(0, tk.END)
    entry_tgl.delete(0, tk.END)
    entry_asal.delete(0, tk.END)
    entry_nisn.delete(0, tk.END)
    entry_ayah.delete(0, tk.END)
    entry_ibu.delete(0, tk.END)
    entry_hp.delete(0, tk.END)
    text_alamat.delete("1.0", tk.END)

# ================= GUI =================

root = tk.Tk()
root.title("Data Siswa Baru")
root.geometry("500x600")
root.resizable(False, False)

# Header
header = tk.Label(root, text="DATA SISWA BARU",
                  font=("Arial", 16, "bold"),
                  bg="#8FD3D8", pady=15)
header.pack(fill="x")

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(fill="both", expand=True)

def buat_label_entry(text, row):
    tk.Label(frame, text=text).grid(row=row, column=0, sticky="w", pady=5)
    entry = tk.Entry(frame, width=40)
    entry.grid(row=row, column=1, pady=5)
    return entry

entry_nama = buat_label_entry("Nama Lengkap", 0)
entry_tgl = buat_label_entry("Tanggal Lahir", 1)
entry_asal = buat_label_entry("Asal Sekolah", 2)
entry_nisn = buat_label_entry("NISN", 3)
entry_ayah = buat_label_entry("Nama Ayah", 4)
entry_ibu = buat_label_entry("Nama Ibu", 5)
entry_hp = buat_label_entry("Nomor Telepon / HP", 6)

# Alamat (Text Area)
tk.Label(frame, text="Alamat").grid(row=7, column=0, sticky="nw", pady=5)
text_alamat = tk.Text(frame, width=30, height=5)
text_alamat.grid(row=7, column=1, pady=5)

# Tombol
frame_btn = tk.Frame(root, bg="#8FD3D8", pady=10)
frame_btn.pack(fill="x")

tk.Button(frame_btn, text="Hapus", bg="#C96A4A", fg="white",
          width=10, command=hapus_data).pack(side="right", padx=10)

tk.Button(frame_btn, text="Simpan", bg="#C96A4A", fg="white",
          width=10, command=simpan_data).pack(side="right")

root.mainloop()