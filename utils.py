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