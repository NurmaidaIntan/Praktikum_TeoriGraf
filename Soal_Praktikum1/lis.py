"""
Praktikum 1 - Largest Monotonically Increasing Subsequence (LIS)

Mencari subsequence naik terpanjang dari sebuah deret angka.
Contoh: [10, 9, 2, 5, 3, 7, 101, 18] -> [2, 5, 7, 101] (panjang 4)

Berisi:
  - lis_dp()    : algoritma Dynamic Programming, O(n^2)
  - lis_fast()  : algoritma binary search, O(n log n)
  - print_dp_table(), benchmark() : fitur tambahan
  - main()      : menu interaktif (input manual / acak / file)
"""

import random
import time
from bisect import bisect_left, bisect_right


# ----------------------------------------------------------------------
# 1. Algoritma inti
# ----------------------------------------------------------------------
def lis_dp(arr, strict=True):
    """
    LIS dengan Dynamic Programming, O(n^2).

    dp[i]   = panjang LIS yang berakhir di indeks i
    prev[i] = indeks elemen sebelumnya dalam LIS tersebut (untuk rekonstruksi)

    strict=True  -> naik murni (a < b)
    strict=False -> naik tidak turun (a <= b), duplikat boleh
    Mengembalikan (subsequence, dp).
    """
    indeks, dp = lis_dp_indices(arr, strict)
    return [arr[i] for i in indeks], dp


def lis_dp_indices(arr, strict=True):
    """
    Sama seperti lis_dp, tetapi mengembalikan INDEKS elemen (bukan nilainya).
    Indeks dipakai untuk pembuktian dan untuk menandai jalur pada pohon.
    Mengembalikan (daftar_indeks, dp).
    """
    n = len(arr)
    if n == 0:
        return [], []

    dp = [1] * n
    prev = [-1] * n

    for i in range(n):
        for j in range(i):
            boleh = arr[j] < arr[i] if strict else arr[j] <= arr[i]
            if boleh and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j

    # indeks akhir dari LIS terpanjang
    akhir = max(range(n), key=lambda k: dp[k])

    # rekonstruksi dengan menelusuri prev dari belakang
    hasil = []
    while akhir != -1:
        hasil.append(akhir)
        akhir = prev[akhir]
    hasil.reverse()
    return hasil, dp


def lis_fast(arr, strict=True):
    """
    LIS dengan binary search, O(n log n).

    tails[k]     = nilai akhir terkecil dari subsequence naik sepanjang k+1
    tails_idx[k] = indeks asli dari nilai tersebut
    """
    n = len(arr)
    if n == 0:
        return []

    tails = []
    tails_idx = []
    prev = [-1] * n
    cari = bisect_left if strict else bisect_right

    for i, x in enumerate(arr):
        pos = cari(tails, x)
        if pos == len(tails):
            tails.append(x)
            tails_idx.append(i)
        else:
            tails[pos] = x
            tails_idx[pos] = i
        prev[i] = tails_idx[pos - 1] if pos > 0 else -1

    hasil = []
    k = tails_idx[-1]
    while k != -1:
        hasil.append(arr[k])
        k = prev[k]
    hasil.reverse()
    return hasil


# ----------------------------------------------------------------------
# 2. Fitur tambahan
# ----------------------------------------------------------------------
def print_dp_table(arr, dp):
    """Menampilkan tabel indeks, nilai, dan dp[i]."""
    print("\nTabel DP:")
    print("Indeks :", " ".join(f"{i:>4}" for i in range(len(arr))))
    print("Nilai  :", " ".join(f"{v:>4}" for v in arr))
    print("dp[i]  :", " ".join(f"{d:>4}" for d in dp))


def benchmark(n=3000):
    """Membandingkan waktu eksekusi kedua algoritma pada data acak."""
    data = [random.randint(1, 100000) for _ in range(n)]

    t0 = time.perf_counter()
    r1, _ = lis_dp(data)
    t1 = time.perf_counter()
    r2 = lis_fast(data)
    t2 = time.perf_counter()

    print(f"\nBenchmark dengan n = {n}")
    print(f"  DP O(n^2)      : {(t1 - t0) * 1000:.2f} ms, panjang LIS = {len(r1)}")
    print(f"  Binary search  : {(t2 - t1) * 1000:.2f} ms, panjang LIS = {len(r2)}")
    print("  Panjang sama   :", "Ya" if len(r1) == len(r2) else "TIDAK (ada bug)")


# ----------------------------------------------------------------------
# 2b. Pohon (seperti gambar di slide) dan pembuktian jawaban
# ----------------------------------------------------------------------
class PohonTerlaluBesar(Exception):
    """Dilempar bila jumlah node pohon melebihi batas yang diizinkan."""


class Node:
    """Satu node pohon. idx = posisi elemen pada deret asli (-1 untuk akar)."""

    def __init__(self, idx, nilai):
        self.idx = idx
        self.nilai = nilai
        self.anak = []


def build_tree(arr, strict=True, batas=2000):
    """
    Membangun pohon seperti pada slide.
      - Akar kosong; anaknya adalah SEMUA elemen deret.
      - Anak sebuah node = elemen yang letaknya SETELAH node itu dan nilainya
        lebih besar (strict) atau lebih besar/sama (tidak strict).
    Setiap jalur dari akar ke bawah adalah satu subsequence naik yang sah,
    jadi pohon ini memuat SEMUA kemungkinan subsequence naik.
    Mengembalikan (akar, jumlah_node_tanpa_akar).
    """
    akar = Node(-1, None)
    jumlah = 0

    def bangun(node):
        nonlocal jumlah
        for j in range(node.idx + 1, len(arr)):
            if node.idx != -1:
                a, b = arr[node.idx], arr[j]
                if not (a < b if strict else a <= b):
                    continue
            jumlah += 1
            if jumlah > batas:
                raise PohonTerlaluBesar(f"Pohon melebihi {batas} node")
            anak = Node(j, arr[j])
            node.anak.append(anak)
            bangun(anak)

    bangun(akar)
    return akar, jumlah


def jalur_terpanjang(akar):
    """
    Mencari semua jalur terpanjang dari akar ke daun.
    Mengembalikan (panjang, daftar_jalur); tiap jalur berupa list Node.
    """
    terbaik = 0
    hasil = []

    def dfs(node, jalur):
        nonlocal terbaik
        if not node.anak:
            if len(jalur) > terbaik:
                terbaik = len(jalur)
                hasil.clear()
            if len(jalur) == terbaik:
                hasil.append(list(jalur))
            return
        for a in node.anak:
            jalur.append(a)
            dfs(a, jalur)
            jalur.pop()

    dfs(akar, [])
    return terbaik, hasil


def tree_to_text(akar, tanda=None):
    """Pohon dalam bentuk teks. Node yang id-nya ada di 'tanda' diberi '*'."""
    tanda = tanda or set()
    baris = ["(akar)"]

    def rec(node, awalan):
        for k, a in enumerate(node.anak):
            terakhir = k == len(node.anak) - 1
            tambah = " *" if id(a) in tanda else ""
            baris.append(awalan + ("`-- " if terakhir else "|-- ") + str(a.nilai) + tambah)
            rec(a, awalan + ("    " if terakhir else "|   "))

    rec(akar, "")
    return "\n".join(baris)


def brute_force_length(arr, strict=True):
    """Panjang LIS dengan mencoba SEMUA subset (hanya untuk data kecil)."""
    from itertools import combinations

    for r in range(len(arr), 0, -1):
        for comb in combinations(arr, r):
            if all((a < b) if strict else (a <= b) for a, b in zip(comb, comb[1:])):
                return r
    return 0


def verifikasi(arr, strict=True, pohon=None, batas_brute=16):
    """
    Membuktikan bahwa jawaban DP benar. Mengembalikan daftar
    (nama_pemeriksaan, lulus, keterangan); lulus = True / False / None (dilewati).
    pohon: (akar, jumlah) bila sudah dibangun, None = bangun di sini,
           False = lewati pemeriksaan pohon.
    """
    if not arr:
        return [("Data kosong", True, "tidak ada subsequence, panjang 0")]

    hasil = []
    ind, _ = lis_dp_indices(arr, strict)
    nilai = [arr[i] for i in ind]
    op = "<" if strict else "<="

    # 1. subsequence valid: urutan posisi asli terjaga
    urut = all(a < b for a, b in zip(ind, ind[1:]))
    hasil.append(("Jawaban adalah subsequence yang sah (urutan asli terjaga)", urut,
                  f"indeks yang dipakai (mulai dari 0): {ind}"))

    # 2. nilai naik
    naik = all((a < b) if strict else (a <= b) for a, b in zip(nilai, nilai[1:]))
    hasil.append(("Nilai pada jawaban naik", naik, f" {op} ".join(str(v) for v in nilai)))

    # 3. dua algoritma berbeda memberi panjang sama
    cepat = lis_fast(arr, strict)
    hasil.append(("Algoritma DP dan O(n log n) memberi panjang yang sama",
                  len(cepat) == len(nilai),
                  f"DP = {len(nilai)}, O(n log n) = {len(cepat)}"))

    # 4. pohon: tidak ada jalur yang lebih panjang
    if pohon is False:
        hasil.append(("Tidak ada jalur lebih panjang pada pohon", None,
                      "dilewati (pohon terlalu besar)"))
    else:
        if pohon is None:
            try:
                pohon = build_tree(arr, strict)
            except PohonTerlaluBesar:
                pohon = False
        if pohon is False:
            hasil.append(("Tidak ada jalur lebih panjang pada pohon", None,
                          "dilewati (pohon terlalu besar)"))
        else:
            akar, jumlah = pohon
            panjang, jalur = jalur_terpanjang(akar)
            jalur_idx = [[n.idx for n in p] for p in jalur]
            termasuk = ind in jalur_idx
            hasil.append(("Tidak ada jalur lebih panjang pada pohon",
                          panjang == len(nilai) and termasuk,
                          f"pohon memuat {jumlah} node = semua subsequence naik; "
                          f"jalur terpanjang = {panjang} (ada {len(jalur)} jalur); "
                          f"jawaban DP {'termasuk' if termasuk else 'TIDAK termasuk'} di dalamnya"))

    # 5. brute force: coba semua kemungkinan subset
    if len(arr) <= batas_brute:
        bf = brute_force_length(arr, strict)
        hasil.append(("Brute force (coba semua subset) memberi panjang yang sama",
                      bf == len(nilai), f"brute force = {bf}, DP = {len(nilai)}"))
    else:
        hasil.append(("Brute force (coba semua subset) memberi panjang yang sama", None,
                      f"dilewati (n = {len(arr)} > {batas_brute})"))
    return hasil


def semua_lulus(hasil):
    """True bila tidak ada pemeriksaan yang gagal (yang dilewati tidak dihitung)."""
    return all(lulus is not False for _, lulus, _ in hasil)


def label_status(lulus):
    return "LULUS" if lulus else ("GAGAL" if lulus is False else "LEWAT")


# ----------------------------------------------------------------------
# 3. Input
# ----------------------------------------------------------------------
def input_manual():
    while True:
        teks = input("Masukkan angka dipisah spasi: ").replace(",", " ").split()
        try:
            return [float(x) if "." in x else int(x) for x in teks]
        except ValueError:
            print("Input tidak valid, hanya boleh angka. Coba lagi.")


def input_acak():
    try:
        n = int(input("Jumlah elemen: "))
        lo = int(input("Nilai minimum: "))
        hi = int(input("Nilai maksimum: "))
        if n < 0 or lo > hi:
            raise ValueError
    except ValueError:
        print("Parameter tidak valid.")
        return None
    data = [random.randint(lo, hi) for _ in range(n)]
    print("Data acak:", data if n <= 50 else f"{data[:50]} ... (total {n})")
    return data


def input_file():
    nama = input("Nama file (angka dipisah spasi/baris baru): ").strip()
    try:
        with open(nama, encoding="utf-8") as f:
            teks = f.read().replace(",", " ").split()
        return [float(x) if "." in x else int(x) for x in teks]
    except FileNotFoundError:
        print("File tidak ditemukan.")
    except ValueError:
        print("Isi file harus berupa angka.")
    return None


# ----------------------------------------------------------------------
# 4. Program utama
# ----------------------------------------------------------------------
def proses(data):
    if not data:
        print("Data kosong, tidak ada subsequence.")
        return
    jenis = input("Naik murni (a<b)? [Y/n]: ").strip().lower()
    strict = jenis != "n"

    hasil, dp = lis_dp(data, strict)
    cepat = lis_fast(data, strict)

    print("\nData            :", data if len(data) <= 50 else f"{len(data)} elemen")
    print("Jenis           :", "naik murni" if strict else "naik tidak turun")
    print("Hasil (DP)      :", hasil)
    print("Panjang LIS     :", len(hasil))
    print("Hasil (O(nlogn)):", cepat)
    print("Panjang sama    :", "Ya" if len(hasil) == len(cepat) else "TIDAK")

    print("\nPembuktian bahwa jawaban benar:")
    bukti = verifikasi(data, strict)
    for k, (nama, lulus, ket) in enumerate(bukti, 1):
        print(f"  {k}. [{label_status(lulus)}] {nama}")
        print(f"       {ket}")
    print("  Kesimpulan:", "JAWABAN TERBUKTI BENAR" if semua_lulus(bukti) else "ADA YANG SALAH")

    if len(data) <= 30 and input("Tampilkan tabel DP? [y/N]: ").strip().lower() == "y":
        print_dp_table(data, dp)


def tampilkan_pohon(data):
    """Mencetak pohon (teks) beserta jalur terpanjangnya."""
    if not data:
        print("Data kosong.")
        return
    strict = input("Naik murni (a<b)? [Y/n]: ").strip().lower() != "n"
    try:
        akar, jumlah = build_tree(data, strict, batas=300)
    except PohonTerlaluBesar:
        print("Pohon terlalu besar untuk dicetak (> 300 node). Gunakan data yang lebih pendek.")
        return
    panjang, jalur = jalur_terpanjang(akar)
    tanda = {id(n) for p in jalur for n in p}
    print("\n" + tree_to_text(akar, tanda))
    print(f"\nJumlah node          : {jumlah}")
    print(f"Panjang jalur terpanjang (LIS): {panjang}")
    print("Jalur terpanjang (ditandai *):")
    for p in jalur:
        print("  " + " -> ".join(str(n.nilai) for n in p))


def main():
    while True:
        print("\n=== Largest Monotonically Increasing Subsequence ===")
        print("1. Input manual")
        print("2. Data acak")
        print("3. Baca dari file")
        print("4. Benchmark DP vs Binary Search")
        print("5. Tampilkan pohon (teks)")
        print("6. Buka tampilan visual (GUI)")
        print("0. Keluar")
        pilih = input("Pilihan: ").strip()

        if pilih == "1":
            proses(input_manual())
        elif pilih == "2":
            data = input_acak()
            if data is not None:
                proses(data)
        elif pilih == "3":
            data = input_file()
            if data is not None:
                proses(data)
        elif pilih == "4":
            try:
                benchmark(int(input("Jumlah elemen (mis. 3000): ")))
            except ValueError:
                print("Masukkan bilangan bulat.")
        elif pilih == "5":
            tampilkan_pohon(input_manual())
        elif pilih == "6":
            try:
                import lis_gui
            except ImportError as e:
                print("Tidak bisa membuka GUI:", e)
            else:
                lis_gui.main()
        elif pilih == "0":
            print("Selesai.")
            break
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
