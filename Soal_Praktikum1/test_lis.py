"""
Test case untuk lis.py.  Jalankan:  python test_lis.py

Setiap test mencetak: data masukan, hasil kedua algoritma, panjang yang
diharapkan, dan pembuktian otomatis, sehingga hasilnya mudah dipahami.
"""

import random
import sys
import unittest

from lis import (
    brute_force_length,
    build_tree,
    jalur_terpanjang,
    label_status,
    lis_dp,
    lis_fast,
    semua_lulus,
    tree_to_text,
    verifikasi,
)


def valid(sub, arr, strict=True):
    """Cek bahwa sub adalah subsequence arr yang naik."""
    it = iter(arr)
    ada = all(any(x == y for y in it) for x in sub)
    naik = all((a < b) if strict else (a <= b) for a, b in zip(sub, sub[1:]))
    return ada and naik


class HasilTest(unittest.TextTestResult):
    """Mencetak judul tiap test dan status akhirnya (LULUS / GAGAL)."""

    nomor = 0

    def startTest(self, test):
        super().startTest(test)
        HasilTest.nomor += 1
        doc = (test._testMethodDoc or test._testMethodName).strip().splitlines()[0]
        print(f"\n{'=' * 72}\nTEST {HasilTest.nomor}: {doc}\n{'-' * 72}")

    def addSuccess(self, test):
        super().addSuccess(test)
        print("  >> HASIL TEST: LULUS")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        print("  >> HASIL TEST: GAGAL")

    def addError(self, test, err):
        super().addError(test, err)
        print("  >> HASIL TEST: ERROR")


class TestLIS(unittest.TestCase):
    # ------------------------------------------------------------------
    def cek(self, arr, panjang_benar, strict=True, tampil=True):
        dp_hasil, _ = lis_dp(arr, strict)
        cepat = lis_fast(arr, strict)
        bukti = verifikasi(arr, strict)

        if tampil:
            print(f"  Data masukan     : {arr}")
            print(f"  Jenis            : {'naik murni (a < b)' if strict else 'naik tidak turun (a <= b)'}")
            print(f"  Panjang diharap  : {panjang_benar}")
            print(f"  Hasil DP         : {dp_hasil}  (panjang {len(dp_hasil)})")
            print(f"  Hasil O(n log n) : {cepat}  (panjang {len(cepat)})")
            print("  Pembuktian otomatis:")
            for nama, lulus, ket in bukti:
                print(f"    [{label_status(lulus)}] {nama}")
                print(f"           {ket}")

        for hasil in (dp_hasil, cepat):
            self.assertEqual(len(hasil), panjang_benar)
            self.assertTrue(valid(hasil, arr, strict))
        self.assertTrue(semua_lulus(bukti))

    # ------------------------------------------------------------------
    def test_contoh_umum(self):
        """Contoh umum: 10 9 2 5 3 7 101 18 -> panjang 4"""
        self.cek([10, 9, 2, 5, 3, 7, 101, 18], 4)

    def test_contoh_slide(self):
        """Deret pada gambar slide: 4 1 13 7 0 2 8 11 3 -> panjang 4"""
        self.cek([4, 1, 13, 7, 0, 2, 8, 11, 3], 4)

    def test_array_kosong(self):
        """Array kosong: tidak ada subsequence, tidak boleh error"""
        print("  Data masukan : []")
        print(f"  Hasil DP         : {lis_dp([])[0]}")
        print(f"  Hasil O(n log n) : {lis_fast([])}")
        self.assertEqual(lis_dp([])[0], [])
        self.assertEqual(lis_fast([]), [])

    def test_satu_elemen(self):
        """Satu elemen: LIS adalah elemen itu sendiri (panjang 1)"""
        self.cek([7], 1)

    def test_semua_naik(self):
        """Semua elemen sudah naik: seluruh deret adalah LIS (panjang 5)"""
        self.cek([1, 2, 3, 4, 5], 5)

    def test_semua_turun(self):
        """Semua elemen turun: LIS hanya satu elemen (panjang 1)"""
        self.cek([5, 4, 3, 2, 1], 1)

    def test_semua_sama_murni(self):
        """Semua sama, naik murni: tidak ada yang naik, panjang 1"""
        self.cek([4, 4, 4, 4], 1, strict=True)

    def test_semua_sama_tidak_murni(self):
        """Semua sama, naik tidak turun: semua boleh dipakai, panjang 4"""
        self.cek([4, 4, 4, 4], 4, strict=False)

    def test_duplikat_murni(self):
        """Ada duplikat, naik murni: 1 3 3 5 5 7 -> panjang 4"""
        self.cek([1, 3, 3, 5, 5, 7], 4, strict=True)

    def test_duplikat_tidak_murni(self):
        """Ada duplikat, naik tidak turun: 1 3 3 5 5 7 -> panjang 6"""
        self.cek([1, 3, 3, 5, 5, 7], 6, strict=False)

    def test_bilangan_negatif(self):
        """Bilangan negatif ikut dihitung: -5 -1 -3 0 -2 4 -> panjang 4"""
        self.cek([-5, -1, -3, 0, -2, 4], 4)

    def test_desimal(self):
        """Bilangan desimal: 1.5 0.5 2.5 2.0 3.0 -> panjang 3"""
        self.cek([1.5, 0.5, 2.5, 2.0, 3.0], 3)

    def test_hasil_pasti(self):
        """Hasil harus tepat: dari 3 1 2 jawabannya [1, 2]"""
        arr = [3, 1, 2]
        print(f"  Data masukan     : {arr}")
        print(f"  Hasil DP         : {lis_dp(arr)[0]}   (diharapkan [1, 2])")
        print(f"  Hasil O(n log n) : {lis_fast(arr)}   (diharapkan [1, 2])")
        self.assertEqual(lis_dp(arr)[0], [1, 2])
        self.assertEqual(lis_fast(arr), [1, 2])

    # ------------------------------------------------------------------
    def test_pohon_sama_dengan_gambar_slide(self):
        """Pohon untuk 4 1 13 7 0 2 8 11 3 sesuai gambar slide (lengkap: 48 node)"""
        arr = [4, 1, 13, 7, 0, 2, 8, 11, 3]
        akar, jumlah = build_tree(arr)
        panjang, jalur = jalur_terpanjang(akar)
        tanda = {id(n) for p in jalur for n in p}
        print(f"  Data masukan : {arr}")
        print("  Pohon (node bertanda * dilalui jalur terpanjang):")
        for baris in tree_to_text(akar, tanda).splitlines():
            print("    " + baris)
        print(f"  Jumlah node            : {jumlah}")
        print("  Catatan: gambar slide hanya menampilkan 47 node; node 11 di bawah jalur")
        print("           0 -> 2 -> 8 tidak digambar, padahal 11 muncul setelah 8 dan lebih besar.")
        print("           Program membangun pohon lengkap, jadi jalur 0-2-8-11 juga terhitung.")
        print(f"  Panjang jalur terpanjang: {panjang}")
        semua = sorted(tuple(n.nilai for n in p) for p in jalur)
        for j in semua:
            print("  Jalur terpanjang       :", " -> ".join(map(str, j)))
        self.assertEqual(jumlah, 48)
        self.assertEqual(panjang, 4)
        self.assertEqual(semua, [(0, 2, 8, 11), (1, 2, 8, 11), (1, 7, 8, 11), (4, 7, 8, 11)])

    def test_semua_jalur_pohon_valid(self):
        """Setiap jalur pada pohon adalah subsequence naik yang sah"""
        random.seed(5)
        arr = [random.randint(0, 9) for _ in range(9)]
        akar, jumlah = build_tree(arr)
        print(f"  Data masukan : {arr}")
        diperiksa = 0

        def periksa(node, jalur):
            nonlocal diperiksa
            for a in node.anak:
                jalur.append(a)
                nilai = [n.nilai for n in jalur]
                self.assertTrue(valid(nilai, arr, True), nilai)
                diperiksa += 1
                periksa(a, jalur)
                jalur.pop()

        periksa(akar, [])
        print(f"  Jumlah jalur (node) pada pohon : {jumlah}")
        print(f"  Jalur yang diperiksa           : {diperiksa}, semuanya subsequence naik yang sah")
        self.assertEqual(diperiksa, jumlah)

    # ------------------------------------------------------------------
    def test_acak_vs_brute_force(self):
        """200 deret acak kecil dibandingkan dengan brute force (mode murni dan tidak murni)"""
        random.seed(1)
        total = 0
        for k in range(200):
            arr = [random.randint(0, 9) for _ in range(random.randint(0, 9))]
            for strict in (True, False):
                benar = brute_force_length(arr, strict)
                self.cek(arr, benar, strict, tampil=(k < 3))   # tampilkan 3 contoh pertama
                total += 1
        print(f"\n  ... {total} pengujian (200 deret x 2 mode) dijalankan dengan cara yang sama;")
        print("      3 contoh pertama ditampilkan di atas, semuanya cocok dengan brute force.")

    def test_data_besar_kedua_algoritma_sama(self):
        """Data besar (2000 angka acak): DP dan O(n log n) harus memberi panjang sama"""
        random.seed(2)
        arr = [random.randint(1, 10**6) for _ in range(2000)]
        dp_hasil = lis_dp(arr)[0]
        cepat = lis_fast(arr)
        print("  Data masukan     : 2000 angka acak antara 1 dan 1.000.000 (seed 2)")
        print(f"  Panjang LIS (DP)        : {len(dp_hasil)}")
        print(f"  Panjang LIS (O(n log n)): {len(cepat)}")
        self.assertEqual(len(dp_hasil), len(cepat))
        self.assertTrue(valid(dp_hasil, arr))
        self.assertTrue(valid(cepat, arr))


if __name__ == "__main__":
    unittest.main(testRunner=unittest.TextTestRunner(
        stream=sys.stdout, resultclass=HasilTest, verbosity=0))
