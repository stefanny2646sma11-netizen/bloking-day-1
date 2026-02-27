import tkinter as tk
from tkinter import ttk, messagebox

class AplikasiParkir:
    def __init__(self, root):
        self.root = root
        self.root.title("Aplikasi Parkir Kelompok 6")
        self.root.geometry("820x520")

        self.data_parkir = []

        # Header
        tk.Label(root, text="Aplikasi Parkir Kelompok 6", font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=3, pady=10)

        # Input & Cari (Perhatikan penggunaan padx)
        tk.Label(root, text="Cari NoPol").grid(row=1, column=0, sticky="w", padx=10)
        self.ent_cari = tk.Entry(root)
        self.ent_cari.grid(row=1, column=1, pady=5)
        tk.Button(root, text="Cari", command=self.cari_data).grid(row=1, column=2, sticky="w", padx=5)

        tk.Label(root, text="No Plat Polisi").grid(row=2, column=0, sticky="w", padx=10)
        self.ent_nopol = tk.Entry(root)
        self.ent_nopol.grid(row=2, column=1, pady=5)

        tk.Label(root, text="Waktu Masuk").grid(row=3, column=0, sticky="w", padx=10)
        self.ent_masuk = tk.Entry(root)
        self.ent_masuk.grid(row=3, column=1, pady=5)

        tk.Label(root, text="Waktu Keluar").grid(row=4, column=0, sticky="w", padx=10)
        self.ent_keluar = tk.Entry(root)
        self.ent_keluar.grid(row=4, column=1, pady=5)

        tk.Label(root, text="Biaya").grid(row=5, column=0, sticky="w", padx=10)
        self.ent_biaya = tk.Entry(root)
        self.ent_biaya.grid(row=5, column=1, pady=5)
        tk.Button(root, text="Hitung & Simpan", command=self.hitung_dan_simpan).grid(row=5, column=2, sticky="w", padx=5)

        # Biaya Per Jam
        tk.Label(root, text="Biaya Per Jam", font=("Arial", 16, "bold"), fg="red").place(x=550, y=70)
        tk.Label(root, text="Rp. 2.000", font=("Arial", 30, "bold"), fg="red").place(x=530, y=100)

        # Tabel 1
        tk.Label(root, text="List Pelanggan Urut Terakhir Keluar", fg="blue").place(x=10, y=250)
        self.tree_terakhir = ttk.Treeview(root, columns=("NoPol", "Masuk", "Keluar", "Biaya"), show='headings', height=6)
        self.setup_tree(self.tree_terakhir)
        self.tree_terakhir.place(x=10, y=275, width=380)

        # Tabel 2
        tk.Label(root, text="List Pelanggan Banyak Bayar", fg="blue").place(x=410, y=250)
        self.tree_banyak = ttk.Treeview(root, columns=("NoPol", "Masuk", "Keluar", "Biaya"), show='headings', height=6)
        self.setup_tree(self.tree_banyak)
        self.tree_banyak.place(x=410, y=275, width=380)

    def setup_tree(self, tree):
        for col in ("NoPol", "Masuk", "Keluar", "Biaya"):
            tree.heading(col, text=col)
            tree.column(col, width=90)

    def hitung_dan_simpan(self):
        try:
            nopol = self.ent_nopol.get()
            masuk = int(self.ent_masuk.get())
            keluar = int(self.ent_keluar.get())
            durasi = keluar - masuk
            if durasi < 0:
                messagebox.showerror("Error", "Waktu keluar tidak boleh lebih kecil dari masuk")
                return
            biaya = durasi * 2000
            self.ent_biaya.delete(0, tk.END)
            self.ent_biaya.insert(0, str(biaya))
            data = {"nopol": nopol, "masuk": masuk, "keluar": keluar, "biaya": biaya}
            self.data_parkir.append(data)
            self.update_tables()
        except ValueError:
            messagebox.showwarning("Input Salah", "Masukkan angka jam yang valid (0-24)")

    def update_tables(self):
        for i in self.tree_terakhir.get_children(): self.tree_terakhir.delete(i)
        for i in self.tree_banyak.get_children(): self.tree_banyak.delete(i)
        for item in reversed(self.data_parkir):
            self.tree_terakhir.insert("", "end", values=(item['nopol'], item['masuk'], item['keluar'], item['biaya']))
        data_urut_biaya = sorted(self.data_parkir, key=lambda x: x['biaya'], reverse=True)
        for item in data_urut_biaya:
            self.tree_banyak.insert("", "end", values=(item['nopol'], item['masuk'], item['keluar'], item['biaya']))

    def cari_data(self):
        cari = self.ent_cari.get()
        found = False
        for item in self.data_parkir:
            if item['nopol'] == cari:
                self.ent_nopol.delete(0, tk.END); self.ent_nopol.insert(0, item['nopol'])
                self.ent_masuk.delete(0, tk.END); self.ent_masuk.insert(0, item['masuk'])
                found = True
                break
        if not found: messagebox.showinfo("Info", "Data tidak ditemukan")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiParkir(root)
    root.mainloop()