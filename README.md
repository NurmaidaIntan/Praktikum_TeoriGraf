# Alur Program Praktikum 1 dan 2 Teori Graf

Kelompok 13:
- Nagita Aliya Sanopa - 5025251032
- Nurmaida Intan Permadani - 5025251040
- Mas Ayu Lana Afiah - 5025251064

## 1. Largest Monotonically Increasing Subsequence
 
Mencari subsequence naik terpanjang dari sebuah deret angka. Contoh: input `10 9 2 5 3 7 101 18` akan menghasilkan output `[2, 5, 7, 101]` (panjang 4). Program memakai algoritma Dynamic Programming O(n²) dan binary search O(n log n), beserta pembuktiannya.
 
### Cara Penggunaan

> Pastikan telah terinstall Python 3 dan matplotlib pada compiler.

```bash
python lis.py          # Menjalankan program dalam tampilan terminal (program utama)
python lis_gui.py      # Menjalankan program dalam tampilan GUI
python test_lis.py     # Menjalankan test case
```
 
Menu pada `lis.py`:
 
| Pilihan | Keterangan | Fungsi |
|---------|--------|---------|
| `1` | Input manual | Memasukkan deret bilangan secara manual |
| `2` | Data acak | Menghasilkan deret bilangan secara acak |
| `3` | Benchmark DP vs binary search | Membandingkan performa algoritma DP dan Binary Search |
| `4` | Tampilkan pohon (teks) | Menampilkan pohon subsequence dalam bentuk teks |
| `5` | Buka tampilan visual (GUI) | Membuka tampilan visual (GUI) |
| `0` | Keluar | Keluar dari program |
 
### Input
 
- **Input manual (1)**: Memasukkan deret bilangan yang dipisahkan dengan spasi, contohnya `4 1 13 7 0 2 8 11 3`.
- **Data acak (2)**: Memasukkan jumlah elemen, nilai minimum, dan nilai maksimum untuk menghasilkan deret secara otomatis.
- **Jenis subsequence**: Memilih `Y` untuk kenaikan murni (a < b) atau `n` untuk kenaikan tidak turun (a ≤ b).
- **GUI**: Memasukkan deret bilangan melalui kolom input, mengatur jenis subsequence dengan centang atau lepas **Naik murni**, lalu klik **Selesaikan & Buktikan**. Terdapat juga tombol **Acak** dan **Contoh slide**.
 
### Output
 
- Data, jenis subsequence, dan hasil LIS dari kedua algoritma beserta panjangnya.
- Pembuktian hasil jawaban benar: subsequence valid, nilai naik, kedua algoritma sama, jalur terpanjang pada pohon, dan brute force untuk data kecil, diakhiri kesimpulan **JAWABAN TERBUKTI BENAR**.
- Tabel DP: Menampilkan indeks, nilai, dan panjang subsequence terbaik pada setiap indeks (opsional).
- Visualisasi pohon: Menampilkan pohon subsequence beserta jalur terpanjangnya. Pada GUI, jalur jawaban diberi warna hijau.
- Benchmark: Menampilkan waktu eksekusi dan perbandingan panjang LIS dari kedua algoritma.

### Contoh Input dan Output

**Input:**

```
4 1 13 7 0 2 8 11 3
```

**Output:**

```bash
=== Largest Monotonically Increasing Subsequence ===
1. Input manual
2. Data acak
3. Benchmark DP vs Binary Search
4. Tampilkan pohon (teks)
5. Buka tampilan visual (GUI)
0. Keluar
Pilihan: 1
Masukkan angka dipisah spasi: 4 1 13 7 0 2 8 11 3
Naik murni (a<b)? [Y/n]: y

Data            : [4, 1, 13, 7, 0, 2, 8, 11, 3]
Jenis           : naik murni
Hasil (DP)      : [4, 7, 8, 11]
Panjang LIS     : 4
Hasil (O(nlogn)): [0, 2, 8, 11]
Panjang sama    : Ya

Pembuktian bahwa jawaban benar:
  1. [LULUS] Jawaban adalah subsequence yang sah (urutan asli terjaga)
       indeks yang dipakai (mulai dari 0): [0, 3, 6, 7]
  2. [LULUS] Nilai pada jawaban naik
       4 < 7 < 8 < 11
  3. [LULUS] Algoritma DP dan O(n log n) memberi panjang yang sama
       DP = 4, O(n log n) = 4
  4. [LULUS] Tidak ada jalur lebih panjang pada pohon
       pohon memuat 48 node = semua subsequence naik; jalur terpanjang = 4 (ada 4 jalur); jawaban DP termasuk di dalamnya
  5. [LULUS] Brute force (coba semua subset) memberi panjang yang sama
       brute force = 4, DP = 4
  Kesimpulan: JAWABAN TERBUKTI BENAR
```

Tampilan GUI:

<img width="959" height="503" alt="Screenshot 2026-12-16 224427" src="https://github.com/user-attachments/assets/304d7766-d077-4cb9-957e-85f6033d023a" />
<img width="959" height="501" alt="Screenshot 2026-12-16 224352" src="https://github.com/user-attachments/assets/7a74f339-1c66-4e2c-9ed6-c74dac92a645" />

---

## 2. The Knight's Tour

Sebuah bidak kuda diletakkan pada sebarang kotak papan catur 8 x 8, lalu bergerak sesuai aturan gerak kuda hingga mengunjungi semua kotak tepat satu kali. Program mendukung dua jenis perjalanan:

- **Open Tour**: perjalanan boleh berakhir di kotak mana saja.
- **Closed Tour**: perjalanan berakhir pada attacking square, yaitu kotak yang berjarak satu langkah kuda dari posisi awal.

Algoritma yang digunakan adalah heuristik Warnsdorff (memilih langkah dengan pilihan langkah berikutnya yang paling sedikit) dengan pemilihan acak saat ada kandidat seimbang. Program mencoba hingga 10.000 kali percobaan hingga solusi ditemukan.

### Cara Penggunaan

> Pastikan telah terinstall Python 3 dan matplotlib pada compiler.

1. Jalankan program dari terminal:

   ```bash
   python knights_tour.py
   ```

2. Pilih jenis perjalanan dengan mengetik `1` (Open Tour) atau `2` (Closed Tour).
3. Masukkan posisi awal kuda dengan format kolom huruf lalu baris angka, misalnya `A1`. Huruf besar maupun kecil dapat diterima.
4. Program akan menampilkan hasil.

### Input

| Input | Nilai yang valid | Contoh |
|-------|------------------|--------|
| Jenis perjalanan | `1` atau `2` | `2` |
| Posisi awal kuda | `A1` sampai `H8` | `D4` |

Jika input tidak valid, program menampilkan pesan `Pilihan tidak valid!` atau `Posisi tidak valid!` lalu berhenti.

### Output

Jika solusi ditemukan, program akan menampilkan:

1. Pesan `Solusi berhasil ditemukan!`, jumlah kotak yang dikunjungi (64), dan jenis perjalanan.
2. Papan hasil: papan 8 x 8 (kolom A-H, baris 1-8) yang berisi nomor urutan langkah 1 sampai 64 pada setiap kotak.
3. Urutan rute: daftar koordinat langkah demi langkah.
4. Visualisasi rute: matplotlib akan menampilkan papan catur dengan panah rute, titik hijau sebagai posisi awal dan titik merah sebagai posisi akhir.

Contoh Output:

```
=============================================
          THE KNIGHT'S TOUR
=============================================

Pilih jenis perjalanan:
1. Open Tour
2. Closed Tour

Masukkan pilihan (1/2): 2
Masukkan posisi awal kuda (A1-H8): D4

Mencari solusi Closed Tour...

Solusi berhasil ditemukan!
Jumlah kotak dikunjungi: 64
Jenis perjalanan: Closed Tour
Posisi akhir dapat kembali ke posisi awal.

HASIL PERJALANAN KUDA
   A  B  C  D  E  F  G  H
8  36 33 14 29 52 27 12  9 
7  15 30 35 40 13 10 51 26 
6  34 37 32 53 28 55  8 11 
5  31 16 39 58 41 50 25 56 
4  38 59 42  1 54 57 46  7 
3  17  2 63 60 45 22 49 24 
2  62 43  4 19 64 47  6 21 
1   3 18 61 44  5 20 23 48 

URUTAN RUTE PERJALANAN:
 1. D4  ->  2. B3  ->  3. A1  ->  4. C2  ->  5. E1  ->  6. G2  ->  7. H4  ->  8. G6
 9. H8  -> 10. F7  -> 11. H6  -> 12. G8  -> 13. E7  -> 14. C8  -> 15. A7  -> 16. B5
17. A3  -> 18. B1  -> 19. D2  -> 20. F1  -> 21. H2  -> 22. F3  -> 23. G1  -> 24. H3
25. G5  -> 26. H7  -> 27. F8  -> 28. E6  -> 29. D8  -> 30. B7  -> 31. A5  -> 32. C6
33. B8  -> 34. A6  -> 35. C7  -> 36. A8  -> 37. B6  -> 38. A4  -> 39. C5  -> 40. D7
41. E5  -> 42. C4  -> 43. B2  -> 44. D1  -> 45. E3  -> 46. G4  -> 47. F2  -> 48. H1
49. G3  -> 50. F5  -> 51. G7  -> 52. E8  -> 53. D6  -> 54. E4  -> 55. F6  -> 56. H5
57. F4  -> 58. D5  -> 59. B4  -> 60. D3  -> 61. C1  -> 62. A2  -> 63. C3  -> 64. E2

```

Visualisasi rute:

<img width="581" height="493" alt="Screenshot 2026-12-16 222022" src="https://github.com/user-attachments/assets/1e39bf42-1122-468d-9a37-4e813b007dd5" />

Jika tidak ada solusi setelah seluruh percobaan, program menampilkan `Solusi tidak ditemukan.`
