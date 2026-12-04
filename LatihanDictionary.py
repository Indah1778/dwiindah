# Pengabungan nilai ujian
nilai_UTS = {"Mady":8, "Roger":5, "Paul":5, "Lucy":7}
nilai_susulan = {"Ken":8, "Andrea":7, "Smith":6}
print("Nilai ujian: ", nilai_UTS)
print("Nilai ujian susulan: ", nilai_susulan)

nilai_UTS.update(nilai_susulan)
print("Gabungan nilai ujian: ", nilai_UTS)

# Nilai ujian setelah Roger, Paul, dan Smith mengikuti remidi
nilai_UTS["Roger"] = 8
nilai_UTS["Paul"] = 8
nilai_UTS["Smith"] = 8
print("Nilai ujian setelah remidi: ", nilai_UTS)

# Nilai ujian lebih dari sama dengan 8
for nama, nilai in nilai_UTS.items():
    if nilai >= 8:
        print("{} Mempunyai nilai {}".format(nama,nilai))





