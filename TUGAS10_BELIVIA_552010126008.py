def hitung_rata(nilai):
  """Menghitung rata-rata dari list 3 nilai."""
  return sum(nilai) / len(nilai)


def status_lulus(rata, batas=75):
  """Menentukan status lulus berdasarkan batas rata-rata."""
  return "Lulus" if rata >= batas else "Tidak Lulus"


def cari_ekstrem(data):
  """Mencari mahasiswa dengan rata-rata tertinggi & terendah."""
  tertinggi = max(data, key=lambda m: hitung_rata(m["nilai"]))
  terendah = min(data, key=lambda m: hitung_rata(m["nilai"]))
  return tertinggi, terendah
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
