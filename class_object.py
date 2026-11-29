class Mahasiswa:
    def __init__(self, nama, nim):
        self.nama = nama
        self.nim = nim

    def perkenalan(self):
        print(f"Halo, saya {self.nama} dengan NIM {self.nim}")


mhs1 = Mahasiswa("Dehan", "12345")
mhs2 = Mahasiswa("Budi", "67890")

mhs1.perkenalan()
mhs2.perkenalan()
print("Nama objek pertama:", mhs1.nama)