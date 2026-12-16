import random
import matplotlib.pyplot as plt
import matplotlib.patches as patches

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


def tampilkan_visualisasi(rute):
    fig, ax = plt.subplots(figsize=(8, 8))

    for baris in range(8):
        for kolom in range(8):
            warna = "#f0d9b5" if (baris + kolom) % 2 == 0 else "#bd8654"

            kotak = patches.Rectangle(
                (kolom - 0.5, baris - 0.5),
                1, 1,
                facecolor=warna,
                edgecolor="black",
                linewidth=0.8
            )

            ax.add_patch(kotak)

    for i in range(len(rute) - 1):
        awal = rute[i]
        akhir = rute[i + 1]

        x1 = awal[1]
        y1 = awal[0]
        x2 = akhir[1]
        y2 = akhir[0]

        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops=dict(
                arrowstyle="->",
                color="black",
                linewidth=1.2,
                mutation_scale=10
            )
        )

    awal = rute[0]
    ax.plot(
        awal[1], awal[0],
        marker="o",
        color="green",
        markersize=9,
        label="Posisi Awal"
    )

    akhir = rute[-1]
    ax.plot(
        akhir[1], akhir[0],
        marker="o",
        color="red",
        markersize=9,
        label="Posisi Akhir"
    )

    ax.set_xlim(-0.5, 7.5)
    ax.set_ylim(-0.5, 7.5)

    ax.set_xticks(range(8))
    ax.set_xticklabels(list("ABCDEFGH"))

    ax.set_yticks(range(8))
    ax.set_yticklabels(range(1, 9))

    ax.set_title("THE KNIGHT'S TOUR", fontsize=16, fontweight="bold")
    ax.set_xlabel("Kolom")
    ax.set_ylabel("Baris")

    ax.set_aspect("equal")
    ax.legend(loc="upper left", bbox_to_anchor=(1, 1))

    plt.tight_layout()
    plt.show()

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
        tampilkan_visualisasi(rute)

main()
