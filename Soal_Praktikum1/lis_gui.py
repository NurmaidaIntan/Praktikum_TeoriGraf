"""
Tampilan visual Praktikum 1 - Largest Monotonically Increasing Subsequence.

Menggambar pohon seperti di slide, menyorot jalur jawaban, dan menampilkan
pembuktian otomatis bahwa jawaban benar.

Jalankan:  python lis_gui.py   (atau pilih menu 6 di lis.py)
"""

import random
import tkinter as tk
from tkinter import messagebox, ttk

from lis import (
    PohonTerlaluBesar,
    build_tree,
    jalur_terpanjang,
    label_status,
    lis_dp_indices,
    semua_lulus,
    verifikasi,
)

CONTOH_SLIDE = "4 1 13 7 0 2 8 11 3"

R = 17            # jari-jari node
DX = 44           # jarak antar daun
DY = 72           # jarak antar tingkat
MARGIN = 40
BATAS_NODE = 600  # pohon lebih besar dari ini tidak digambar

HIJAU, HIJAU_MUDA = "#1b9e4b", "#c8f0d5"
ORANYE, ORANYE_MUDA = "#e8860c", "#ffe2b8"
ABU, PUTIH = "#9aa0a6", "#ffffff"


def parse_angka(teks):
    """Mengubah teks 'a b c' atau 'a,b,c' menjadi list angka."""
    bagian = teks.replace(",", " ").split()
    if not bagian:
        raise ValueError("Data kosong. Masukkan minimal satu angka.")
    hasil = []
    for b in bagian:
        try:
            hasil.append(int(b))
        except ValueError:
            try:
                hasil.append(float(b))
            except ValueError:
                raise ValueError(f"'{b}' bukan angka.") from None
    return hasil


def fmt(v):
    return f"{v:g}" if isinstance(v, float) else str(v)


class App:
    def __init__(self, master):
        self.m = master
        master.title("LIS - Visual Pohon dan Pembuktian")
        master.geometry("1150x780")

        # --- baris input -------------------------------------------------
        atas = ttk.Frame(master, padding=8)
        atas.pack(fill="x")
        ttk.Label(atas, text="Deret angka:").pack(side="left")
        self.var_teks = tk.StringVar(value=CONTOH_SLIDE)
        entri = ttk.Entry(atas, textvariable=self.var_teks, width=46)
        entri.pack(side="left", padx=6)
        entri.bind("<Return>", lambda _e: self.selesaikan())
        self.var_murni = tk.BooleanVar(value=True)
        ttk.Checkbutton(atas, text="Naik murni (a < b)", variable=self.var_murni,
                        command=self.selesaikan).pack(side="left", padx=6)
        ttk.Button(atas, text="Selesaikan & Buktikan", command=self.selesaikan).pack(side="left", padx=4)
        ttk.Button(atas, text="Acak", command=self.acak).pack(side="left", padx=4)
        ttk.Button(atas, text="Contoh slide", command=self.contoh).pack(side="left", padx=4)

        # --- legenda -----------------------------------------------------
        leg = ttk.Frame(master, padding=(8, 0))
        leg.pack(fill="x")
        for warna, ket in ((HIJAU_MUDA, "Jawaban program (hasil DP)"),
                           (ORANYE_MUDA, "Jalur terpanjang lainnya (panjangnya sama)"),
                           (PUTIH, "Subsequence naik lain (lebih pendek)")):
            tk.Label(leg, width=2, bg=warna, relief="solid", bd=1).pack(side="left")
            ttk.Label(leg, text=ket).pack(side="left", padx=(4, 16))
        ttk.Label(leg, text="(seret mouse untuk menggeser pohon)").pack(side="right")

        # --- kanvas pohon + laporan -------------------------------------
        pw = ttk.PanedWindow(master, orient="vertical")
        pw.pack(fill="both", expand=True, padx=8, pady=8)

        bingkai = ttk.Frame(pw)
        self.kanvas = tk.Canvas(bingkai, bg="white", highlightthickness=1,
                                highlightbackground="#cccccc")
        sx = ttk.Scrollbar(bingkai, orient="horizontal", command=self.kanvas.xview)
        sy = ttk.Scrollbar(bingkai, orient="vertical", command=self.kanvas.yview)
        self.kanvas.configure(xscrollcommand=sx.set, yscrollcommand=sy.set)
        sy.pack(side="right", fill="y")
        sx.pack(side="bottom", fill="x")
        self.kanvas.pack(fill="both", expand=True)
        pw.add(bingkai, weight=3)

        bingkai2 = ttk.Frame(pw)
        self.teks = tk.Text(bingkai2, height=12, wrap="word", font=("Consolas", 10),
                            padx=8, pady=6)
        sc = ttk.Scrollbar(bingkai2, command=self.teks.yview)
        self.teks.configure(yscrollcommand=sc.set)
        sc.pack(side="right", fill="y")
        self.teks.pack(fill="both", expand=True)
        pw.add(bingkai2, weight=2)

        self.teks.tag_configure("judul", font=("Consolas", 11, "bold"))
        self.teks.tag_configure("tebal", font=("Consolas", 10, "bold"))
        self.teks.tag_configure("ok", foreground=HIJAU, font=("Consolas", 10, "bold"))
        self.teks.tag_configure("gagal", foreground="#c62828", font=("Consolas", 10, "bold"))
        self.teks.tag_configure("lewat", foreground="#757575", font=("Consolas", 10, "bold"))
        self.teks.tag_configure("simpulan_ok", foreground="white", background=HIJAU,
                                font=("Consolas", 11, "bold"))
        self.teks.tag_configure("simpulan_gagal", foreground="white", background="#c62828",
                                font=("Consolas", 11, "bold"))

        k = self.kanvas
        k.bind("<ButtonPress-1>", lambda e: k.scan_mark(e.x, e.y))
        k.bind("<B1-Motion>", lambda e: k.scan_dragto(e.x, e.y, gain=1))
        k.bind("<MouseWheel>", lambda e: k.yview_scroll(int(-e.delta / 120), "units"))
        k.bind("<Shift-MouseWheel>", lambda e: k.xview_scroll(int(-e.delta / 120), "units"))

        self.selesaikan()

    # ------------------------------------------------------------------
    def acak(self):
        n = random.randint(6, 10)
        self.var_teks.set(" ".join(str(random.randint(0, 15)) for _ in range(n)))
        self.selesaikan()

    def contoh(self):
        self.var_teks.set(CONTOH_SLIDE)
        self.selesaikan()

    def selesaikan(self):
        try:
            arr = parse_angka(self.var_teks.get())
        except ValueError as e:
            messagebox.showwarning("Input tidak valid", str(e))
            return
        strict = self.var_murni.get()
        indeks, dp = lis_dp_indices(arr, strict)

        self.kanvas.delete("all")
        try:
            pohon = build_tree(arr, strict, batas=BATAS_NODE)
        except PohonTerlaluBesar:
            pohon = False
            self.kanvas.create_text(
                20, 20, anchor="nw", font=("Segoe UI", 11), fill="#c62828",
                text=(f"Pohon terlalu besar untuk digambar (lebih dari {BATAS_NODE} node).\n"
                      "Kurangi jumlah angka (sekitar 12 atau kurang).\n"
                      "Jawaban dan pembuktian tetap dihitung di panel bawah."))
            self.kanvas.configure(scrollregion=(0, 0, 10, 10))
        else:
            self.gambar(pohon, indeks)
        self.laporan(arr, strict, pohon, indeks, dp)

    # ------------------------------------------------------------------
    @staticmethod
    def id_node_dp(akar, indeks):
        """Node-node pada pohon yang dilalui jawaban DP."""
        ids, node = set(), akar
        for i in indeks:
            node = next((a for a in node.anak if a.idx == i), None)
            if node is None:
                break
            ids.add(id(node))
        return ids

    def gambar(self, pohon, indeks):
        akar, jumlah = pohon
        panjang, jalur = jalur_terpanjang(akar)
        id_dp = self.id_node_dp(akar, indeks)
        id_panjang = {id(n) for p in jalur for n in p}

        # tata letak: daun berurutan, induk di tengah anak-anaknya
        pos, slot = {}, [0]

        def tata(node, d):
            if node.anak:
                xs = [tata(a, d + 1) for a in node.anak]
                x = (xs[0] + xs[-1]) / 2
            else:
                x = slot[0]
                slot[0] += 1
            pos[id(node)] = (x, d)
            return x

        tata(akar, 0)
        lebar = (max(slot[0], 1) - 1) * DX + 2 * MARGIN
        tinggi = max(d for _, d in pos.values()) * DY + 2 * MARGIN
        self.kanvas.update_idletasks()
        ox = max(0, (self.kanvas.winfo_width() - lebar) / 2)

        def xy(node):
            x, d = pos[id(node)]
            return ox + MARGIN + x * DX, MARGIN + d * DY

        def prioritas(node):
            return 2 if id(node) in id_dp else (1 if id(node) in id_panjang else 0)

        garis, simpul = [], []

        def kumpul(node):
            simpul.append(node)
            for a in node.anak:
                garis.append((prioritas(a), node, a))
                kumpul(a)

        kumpul(akar)

        k = self.kanvas
        gaya_garis = {0: (ABU, 1), 1: (ORANYE, 3), 2: (HIJAU, 4)}
        for pr, p, c in sorted(garis, key=lambda t: t[0]):   # sorot digambar terakhir
            warna, tebal = gaya_garis[pr]
            (x1, y1), (x2, y2) = xy(p), xy(c)
            k.create_line(x1, y1, x2, y2, fill=warna, width=tebal)

        for node in sorted(simpul, key=prioritas):
            x, y = xy(node)
            if node is akar:
                k.create_oval(x - R, y - R, x + R, y + R, fill=PUTIH, outline="#444", width=2)
                k.create_text(x, y, text="mulai", font=("Segoe UI", 7), fill="#444")
                continue
            pr = prioritas(node)
            isi, garis_tepi, lebar_tepi = {0: (PUTIH, ABU, 1),
                                           1: (ORANYE_MUDA, ORANYE, 2),
                                           2: (HIJAU_MUDA, HIJAU, 3)}[pr]
            k.create_oval(x - R, y - R, x + R, y + R, fill=isi, outline=garis_tepi, width=lebar_tepi)
            k.create_text(x, y, text=fmt(node.nilai), font=("Segoe UI", 10, "bold"))

        k.create_text(8, 6, anchor="nw", font=("Segoe UI", 9), fill="#555",
                      text=f"Pohon: {jumlah} node (semua subsequence naik). "
                           f"Jalur terpanjang = {panjang} node, ada {len(jalur)} jalur.")
        k.configure(scrollregion=(0, 0, max(lebar, k.winfo_width()), tinggi + MARGIN))
        k.xview_moveto(0)
        k.yview_moveto(0)

    # ------------------------------------------------------------------
    def laporan(self, arr, strict, pohon, indeks, dp):
        t = self.teks
        t.configure(state="normal")
        t.delete("1.0", "end")
        nilai = [arr[i] for i in indeks]

        t.insert("end", f"Data    : {[fmt(v) for v in arr]}\n".replace("'", ""))
        t.insert("end", f"Jenis   : {'naik murni (a < b)' if strict else 'naik tidak turun (a <= b)'}\n")
        t.insert("end", f"JAWABAN : {[fmt(v) for v in nilai]}".replace("'", "")
                 + f"   -> panjang {len(nilai)}\n", "judul")

        if len(arr) <= 20:
            t.insert("end", "\nTabel DP (dp[i] = panjang LIS yang berakhir di indeks i)\n", "tebal")
            t.insert("end", "indeks : " + " ".join(f"{i:>4}" for i in range(len(arr))) + "\n")
            t.insert("end", "nilai  : " + " ".join(f"{fmt(v):>4}" for v in arr) + "\n")
            t.insert("end", "dp[i]  : " + " ".join(f"{d:>4}" for d in dp) + "\n")

        t.insert("end", "\nPEMBUKTIAN OTOMATIS\n", "judul")
        bukti = verifikasi(arr, strict, pohon)
        for no, (nama, lulus, ket) in enumerate(bukti, 1):
            tag = "ok" if lulus else ("gagal" if lulus is False else "lewat")
            t.insert("end", f"{no}. [{label_status(lulus)}] ", tag)
            t.insert("end", f"{nama}\n", "tebal")
            t.insert("end", f"      {ket}\n")

        t.insert("end", "\n")
        if semua_lulus(bukti):
            t.insert("end", " KESIMPULAN: JAWABAN TERBUKTI BENAR ", "simpulan_ok")
            t.insert("end", "\nPohon memuat semua subsequence naik, jadi jalur terpanjangnya pasti LIS.\n")
        else:
            t.insert("end", " KESIMPULAN: ADA PEMERIKSAAN YANG GAGAL ", "simpulan_gagal")
            t.insert("end", "\n")
        t.configure(state="disabled")


def main():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    main()
