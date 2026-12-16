
import random

UKURAN = 8

GERAKAN = [
    (-2, -1), (-2, 1),
    (-1, -2), (-1, 2),
    (1, -2), (1, 2),
    (2, -1), (2, 1)
]


def cek_posisi(baris, kolom):
    return 0 <= baris < UKURAN and 0 <= kolom < UKURAN


def hitung_langkah(baris, kolom, dikunjungi):
    jumlah = 0

    for gerak_baris, gerak_kolom in GERAKAN:
        baris_baru = baris + gerak_baris
        kolom_baru = kolom + gerak_kolom

        if cek_posisi(baris_baru, kolom_baru):
            if (baris_baru, kolom_baru) not in dikunjungi:
                jumlah += 1

    return jumlah


def cari_solusi(posisi_awal, jenis_tour):
    batas_percobaan = 10000

    for percobaan in range(batas_percobaan):
        rute = [posisi_awal]
        dikunjungi = {posisi_awal}

        while len(rute) < 64:
            baris, kolom = rute[-1]
            kandidat = []

            for gerak_baris, gerak_kolom in GERAKAN:
                baris_baru = baris + gerak_baris
                kolom_baru = kolom + gerak_kolom

                posisi_baru = (baris_baru, kolom_baru)

                if cek_posisi(baris_baru, kolom_baru):
                    if posisi_baru not in dikunjungi:
                        kandidat.append(posisi_baru)

            if len(kandidat) == 0:
                break

            random.shuffle(kandidat)

            kandidat.sort(
                key=lambda posisi: hitung_langkah(
                    posisi[0],
                    posisi[1],
                    dikunjungi | {posisi}
                )
            )

            langkah = kandidat[0]

            rute.append(langkah)
            dikunjungi.add(langkah)

        if len(rute) == 64:
            if jenis_tour == 1:
                return rute

            posisi_akhir = rute[-1]
            selisih_baris = abs(posisi_akhir[0] - posisi_awal[0])
            selisih_kolom = abs(posisi_akhir[1] - posisi_awal[1])

            if (selisih_baris, selisih_kolom) in [(1, 2), (2, 1)]:
                return rute

    return None


def tampilkan_papan(rute):
    papan = [[0 for kolom in range(8)] for baris in range(8)]

    for nomor, posisi in enumerate(rute, 1):
        baris, kolom = posisi
        papan[baris][kolom] = nomor

    print("\nHASIL PERJALANAN KUDA")
    print("   A  B  C  D  E  F  G  H")

    for baris in range(7, -1, -1):
        print(baris + 1, end="  ")

        for kolom in range(8):
            print(f"{papan[baris][kolom]:2}", end=" ")

        print()


def tampilkan_rute(rute):
    huruf = "ABCDEFGH"

    print("\nURUTAN RUTE PERJALANAN:")
    
    for nomor, posisi in enumerate(rute, 1):
        baris, kolom = posisi
        koordinat = huruf[kolom] + str(baris + 1)

        print(f"{nomor:2}. {koordinat}", end="")

        if nomor % 8 == 0:
            print()
        else:
            print("  -> ", end="")

    print()


def main():
    print("=" * 45)
    print("          THE KNIGHT'S TOUR")
    print("=" * 45)

    print("\nPilih jenis perjalanan:")
    print("1. Open Tour")
    print("2. Closed Tour")

    pilihan = input("\nMasukkan pilihan (1/2): ")

    if pilihan not in ["1", "2"]:
        print("Pilihan tidak valid!")
        return

    posisi = input("Masukkan posisi awal kuda (A1-H8): ").upper()

    if len(posisi) != 2:
        print("Posisi tidak valid!")
        return

    huruf = "ABCDEFGH"

    if posisi[0] not in huruf or posisi[1] not in "12345678":
        print("Posisi tidak valid!")
        return

    kolom = huruf.index(posisi[0])
    baris = int(posisi[1]) - 1

    posisi_awal = (baris, kolom)

    if pilihan == "1":
        print("\nMencari solusi Open Tour...")
    else:
        print("\nMencari solusi Closed Tour...")

    rute = cari_solusi(posisi_awal, int(pilihan))

    if rute is None:
        print("\nSolusi tidak ditemukan.")
    else:
        print("\nSolusi berhasil ditemukan!")
        print("Jumlah kotak dikunjungi:", len(rute))

        if pilihan == "1":
            print("Jenis perjalanan: Open Tour")
        else:
            print("Jenis perjalanan: Closed Tour")
            print("Posisi akhir dapat kembali ke posisi awal.")

        tampilkan_papan(rute)
        tampilkan_rute(rute)
        
main()
