from utils import cari_ekstrem, hitung_rata, status_lulus


def tampilkan_hasil(data):
  """Menampilkan rata-rata, status lulus, dan nilai tertinggi/terendah."""
  for m in data:
    rata = hitung_rata(m["nilai"])
    print(f"{m['nama']}: rata-rata = {rata:.2f} ({status_lulus(rata)})")
  tinggi, rendah = cari_ekstrem(data)
  print(f"Tertinggi: {tinggi['nama']} ({hitung_rata(tinggi['nilai']):.2f})")
  print(f"Terendah : {rendah['nama']} ({hitung_rata(rendah['nilai']):.2f})")


if __name__ == "__main__":
  mahasiswa = [
      {"nama": "Alya", "nilai": [85, 80, 90]},
      {"nama": "Bima", "nilai": [70, 72, 68]},
      {"nama": "Citra", "nilai": [90, 92, 88]},
  ]
  tampilkan_hasil(mahasiswa)