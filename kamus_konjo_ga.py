import random

KAMUS = {
    "BUNGUNG":  "sumur",
    "MINRO":   "pulang",
    "BOYA":   "cari",
    "BOSI":    "hujan",
    "ALLO":    "hari",
    "BULANG":  "bulan",
    "BANGNGI": "malam",
    "TAYANG":  "tunggu",
    "BATTU":   "datang",
    "GITTE":   "kita",
    "URANG":   "teman",
    "BAJIK":   "baik",
    "LEMPARA": "lempar",
}

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

POP_SIZE = 6
MUTATION_RATE = 0.10   

class GAState:
    def __init__(self):
        self.target = None
        self.arti = None
        self.population = []
        self.fitness = []
        self.probabilitas = []
        self.interval = []
        self.parents = []
        self.children = []
        self.generasi = 0
        self.sudah_seleksi = False
        self.sudah_crossover = False


state = GAState()

def garis(char="-", n=60):
    print(char * n)


def cek_target_siap():
    if state.target is None:
        print("\n[!] Silakan jalankan menu '3. Jalankan Algoritma Genetika'")
        print("    terlebih dahulu untuk memilih kata target.\n")
        return False
    return True


def hitung_fitness_populasi(populasi):
    """Fitness = (jumlah huruf yang cocok pada posisi yang sama) / panjang kata."""
    hasil = []
    for individu in populasi:
        cocok = sum(1 for a, b in zip(individu, state.target) if a == b)
        hasil.append(cocok / len(state.target))
    return hasil

def menu_tampilkan_kamus():
    print("\nDAFTAR KATA DALAM KAMUS BAHASA KONJO (DIALEK BANTAENG)")
    garis()
    print(f"{'No':<4}{'Kata (Konjo)':<15}{'Arti (Indonesia)':<20}")
    garis()
    for i, (kata, arti) in enumerate(KAMUS.items(), start=1):
        print(f"{i:<4}{kata:<15}{arti:<20}")
    garis()
    print(f"Total kata dalam kamus: {len(KAMUS)}\n")

def menu_cari_kata():
    kata = input("Masukkan kata (Konjo) yang ingin dicari: ").strip().upper()
    if kata in KAMUS:
        print(f"\nKata '{kata}' ditemukan di kamus.")
        print(f"Arti  : {KAMUS[kata]}\n")
    else:
        print(f"\nKata '{kata}' TIDAK ditemukan dalam kamus.\n")

def menu_jalankan_ga():
    print("\n=== JALANKAN ALGORITMA GENETIKA ===")
    menu_tampilkan_kamus()
    pilihan = input(
        "Pilih NOMOR kata pada kamus di atas sebagai kata TARGET pencarian: "
    ).strip()

    daftar_kata = list(KAMUS.keys())
    try:
        idx = int(pilihan) - 1
        target = daftar_kata[idx]
    except (ValueError, IndexError):
        print("Pilihan tidak valid. Kembali ke menu utama.\n")
        return

    state.target = target
    state.arti = KAMUS[target]
    state.generasi = 0
    state.sudah_seleksi = False
    state.sudah_crossover = False

    panjang = len(state.target)
    state.population = [
        "".join(random.choice(ALPHABET) for _ in range(panjang))
        for _ in range(POP_SIZE)
    ]
    state.fitness = hitung_fitness_populasi(state.population)

    print(f"\nKata target terpilih : {state.target}  (arti: {state.arti})")
    print(f"Panjang kromosom     : {panjang} gen")
    print(f"Ukuran populasi      : {POP_SIZE} individu\n")
    print("Populasi awal (representasi individu) berhasil dibangkitkan.")
    print("Silakan lanjutkan ke menu 4-9 secara berurutan:")
    print("  4. Tampilkan Populasi")
    print("  5. Hasil Fitness")
    print("  6. Seleksi Roulette")
    print("  7. Cross Over")
    print("  8. Mutasi")
    print("  9. Generasi Baru\n")

def menu_tampilkan_populasi():
    if not cek_target_siap():
        return
    print(f"\n=== POPULASI SAAT INI (Generasi ke-{state.generasi}) ===")
    print(f"Kata target : {state.target}")
    garis()
    print(f"{'Individu':<10}{'Kromosom':<15}")
    garis()
    for i, ind in enumerate(state.population, start=1):
        print(f"I{i:<9}{ind:<15}")
    garis()
    print()

def menu_hasil_fitness():
    if not cek_target_siap():
        return
    state.fitness = hitung_fitness_populasi(state.population)
    print(f"\n=== PERHITUNGAN FITNESS (Generasi ke-{state.generasi}) ===")
    print(f"Target : {state.target}")
    garis()
    print(f"{'Individu':<10}{'Kromosom':<12}{'Huruf Benar':<14}{'Fitness':<10}")
    garis()
    for i, (ind, fit) in enumerate(zip(state.population, state.fitness), start=1):
        benar = round(fit * len(state.target))
        print(f"I{i:<9}{ind:<12}{benar:<14}{fit:<10.3f}")
    garis()
    print(f"Total Fitness : {sum(state.fitness):.3f}\n")

def menu_seleksi_roulette():
    if not cek_target_siap():
        return
    state.fitness = hitung_fitness_populasi(state.population)
    total_fitness = sum(state.fitness)

    print(f"\n=== SELEKSI ROULETTE WHEEL (Generasi ke-{state.generasi}) ===")
    garis()

    if total_fitness == 0:
        probabilitas = [1 / len(state.population)] * len(state.population)
        print("Catatan: total fitness populasi = 0, sehingga probabilitas")
        print("seleksi dibagi merata ke semua individu.\n")
    else:
        probabilitas = [f / total_fitness for f in state.fitness]

    interval = []
    batas_bawah = 0.0
    for p in probabilitas:
        batas_atas = batas_bawah + p
        interval.append((batas_bawah, batas_atas))
        batas_bawah = batas_atas

    state.probabilitas = probabilitas
    state.interval = interval

    print(f"{'Individu':<10}{'Fitness':<10}{'Probabilitas':<14}{'Interval':<20}")
    garis()
    for i, (ind, fit, p, (lo, hi)) in enumerate(
        zip(state.population, state.fitness, probabilitas, interval), start=1
    ):
        print(f"I{i:<9}{fit:<10.3f}{p:<14.3f}{f'{lo:.3f} - {hi:.3f}':<20}")
    garis()

    parents = []
    print("\nProses undian (spin) roulette wheel:")
    for putaran in range(POP_SIZE):
        r = random.random()
        terpilih = 0
        for i, (lo, hi) in enumerate(interval):
            if lo <= r < hi or (i == len(interval) - 1 and r <= hi):
                terpilih = i
                break
        parents.append(state.population[terpilih])
        print(f"  Putaran {putaran + 1}: angka acak r = {r:.3f}  -> individu I{terpilih + 1} ({state.population[terpilih]}) terpilih")

    state.parents = parents
    state.sudah_seleksi = True
    print("\nIndividu yang terpilih sebagai induk (parent):")
    print(", ".join(parents))
    print()

def menu_cross_over():
    if not cek_target_siap():
        return
    if not state.sudah_seleksi:
        print("\n[!] Silakan jalankan menu '6. Seleksi Roulette' terlebih dahulu.\n")
        return

    print(f"\n=== CROSS OVER (Generasi ke-{state.generasi}) ===")
    garis()

    children = []
    pasangan_no = 1
    i = 0
    while i < len(state.parents) - 1:
        p1, p2 = state.parents[i], state.parents[i + 1]
        titik_potong = random.randint(1, len(p1) - 1)
        c1 = p1[:titik_potong] + p2[titik_potong:]
        c2 = p2[:titik_potong] + p1[titik_potong:]
        print(f"Pasangan {pasangan_no}:")
        print(f"  Parent 1 : {p1}")
        print(f"  Parent 2 : {p2}")
        print(f"  Titik potong (posisi ke-{titik_potong})")
        print(f"  Child 1  : {p1[:titik_potong]} + {p2[titik_potong:]} = {c1}")
        print(f"  Child 2  : {p2[:titik_potong]} + {p1[titik_potong:]} = {c2}\n")
        children.extend([c1, c2])
        pasangan_no += 1
        i += 2

    if len(state.parents) % 2 == 1:
        children.append(state.parents[-1])

    state.children = children
    state.sudah_crossover = True

    print("Hasil seluruh Child (offspring) dari crossover:")
    for idx, c in enumerate(children, start=1):
        print(f"  Child {idx}: {c}")
    print()

def menu_mutasi():
    if not cek_target_siap():
        return
    if not state.sudah_crossover:
        print("\n[!] Silakan jalankan menu '7. Cross Over' terlebih dahulu.\n")
        return

    print(f"\n=== MUTASI GEN (Generasi ke-{state.generasi}) ===")
    print(f"Peluang mutasi per gen: {MUTATION_RATE:.2f}")
    garis()

    hasil_mutasi = []
    for idx, individu in enumerate(state.children, start=1):
        gen_list = list(individu)
        ada_mutasi = False
        catatan = []
        for pos in range(len(gen_list)):
            r = random.random()
            if r < MUTATION_RATE:
                lama = gen_list[pos]
                baru = random.choice(ALPHABET)
                gen_list[pos] = baru
                ada_mutasi = True
                catatan.append(f"posisi {pos + 1}: {lama} -> {baru} (r={r:.3f})")
        hasil = "".join(gen_list)
        hasil_mutasi.append(hasil)
        print(f"Child {idx}: {individu}  =>  {hasil}")
        if ada_mutasi:
            for c in catatan:
                print(f"    * mutasi di {c}")
        else:
            print("    (tidak ada gen yang bermutasi)")

    state.children = hasil_mutasi
    print()

def menu_generasi_baru():
    if not cek_target_siap():
        return
    if not state.children:
        print("\n[!] Belum ada child. Jalankan menu 6, 7, dan 8 terlebih dahulu.\n")
        return

    state.population = state.children
    state.generasi += 1
    state.fitness = hitung_fitness_populasi(state.population)
    state.children = []
    state.sudah_seleksi = False
    state.sudah_crossover = False

    print(f"\n=== POPULASI BARU TERBENTUK: GENERASI KE-{state.generasi} ===")
    garis()
    print(f"{'Individu':<10}{'Kromosom':<12}{'Huruf Benar':<14}{'Fitness':<10}")
    garis()
    terbaik_fit = -1
    terbaik_ind = None
    for i, (ind, fit) in enumerate(zip(state.population, state.fitness), start=1):
        benar = round(fit * len(state.target))
        print(f"I{i:<9}{ind:<12}{benar:<14}{fit:<10.3f}")
        if fit > terbaik_fit:
            terbaik_fit = fit
            terbaik_ind = ind
    garis()
    print(f"Individu terbaik generasi ke-{state.generasi}: {terbaik_ind} "
        f"(fitness = {terbaik_fit:.3f})")

    if terbaik_ind == state.target:
        print(f"\n*** SOLUSI DITEMUKAN! Kata target '{state.target}' berhasil dicocokkan. ***")
    print()

def tampilkan_menu():
    print("\n=== Kamus Bahasa Daerah (Konjo - Dialek Bantaeng) ===\n")
    print("1. Tampilkan Kamus")
    print("2. Cari Kata")
    print("3. Jalankan Algoritma Genetika")
    print("4. Tampilkan Populasi")
    print("5. Hasil Fitness")
    print("6. Seleksi Roulette")
    print("7. Cross Over")
    print("8. Mutasi")
    print("9. Generasi Baru")
    print("10. Keluar")


def main():
    aksi = {
        "1": menu_tampilkan_kamus,
        "2": menu_cari_kata,
        "3": menu_jalankan_ga,
        "4": menu_tampilkan_populasi,
        "5": menu_hasil_fitness,
        "6": menu_seleksi_roulette,
        "7": menu_cross_over,
        "8": menu_mutasi,
        "9": menu_generasi_baru,
    }
    while True:
        tampilkan_menu()
        pilih = input("Pilih menu (1-10): ").strip()
        if pilih == "10":
            print("\nTerima kasih. Program selesai.\n")
            break
        elif pilih in aksi:
            aksi[pilih]()
        else:
            print("\n[!] Pilihan tidak valid, coba lagi.\n")


if __name__ == "__main__":
    main()
