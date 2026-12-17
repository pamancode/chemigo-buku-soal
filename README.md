# Buku Soal ChemiGo

Buku latihan **600 soal hukum dasar kimia** untuk SMA kelas X, dalam bentuk website yang enak dibaca dan dicatat. Tiap soal dilengkapi kunci jawaban, pembahasan langkah demi langkah, dan alasan kenapa pilihan lain salah. Tidak ada timer dan tidak ada game, jadi cocok untuk belajar sendiri, mengajar di kelas, atau dicetak.

Soal-soalnya sama dengan menu Materi di aplikasi [ChemiGo](https://github.com/pamancode/chemigo), lengkap dengan kode soal yang sama.

## Isi

| Bab | Hukum | Soal | Buku acuan |
|---|---|---|---|
| 1 | Hukum Kekekalan Massa (Lavoisier) | 150 | Bab 4, hal. 84–89 |
| 2 | Hukum Perbandingan Tetap (Proust) | 150 | Bab 4, hal. 90–93 |
| 3 | Hukum Perbandingan Berganda (Dalton) | 150 | Bab 4, hal. 93–95 |
| 4 | Hukum Perbandingan Volume (Gay-Lussac), Avogadro, dan konsep mol | 150 | Bab 4, hal. 82–83, 90–92, 95–96 |

Tiap bab dibuka dengan ringkasan teori dan rujukan halaman buku, lalu soal dikelompokkan menurut jenisnya.

## Sumber

- **Buku acuan:** Puspaningsih, A. R., Tjahjadarmawan, E., & Krisdianti, N. R. (2021). *Ilmu Pengetahuan Alam untuk SMA Kelas X*. Jakarta: Pusat Kurikulum dan Perbukuan, Kemendikbudristek. Cetakan pertama. ISBN 978-602-244-380-3. Bab 4 “Hukum Dasar Kimia di Sekitar Kita”, hal. 75–104.
- **Soal tidak diambil dari buku atau Ujian Nasional.** Semua soal disusun otomatis oleh program ChemiGo, dan semua angkanya dihitung oleh program sehingga kunci jawabannya selalu cocok.
- Teori di website ditulis ulang dengan kata-kata sendiri. Isi buku acuan tidak disalin karena hak ciptanya ada pada Kemendikbudristek.
- **Setiap soal punya baris Sumber**: kode soal, keterangan bahwa soal disusun ChemiGo, dan subbab serta halaman buku acuan tempat materinya dibahas.
- Soal volume gas pada STP (22,4 L/mol) tidak dibahas di buku acuan, jadi ditandai sebagai **Pengayaan** dan merujuk ke Flowers, P., dkk. (2019). *Chemistry 2e*. OpenStax, subbab 9.2 (lisensi CC BY-NC-SA 4.0).

Rincian lengkap ada di halaman *Sumber dan catatan* di website.

## Cara memakai

- **Pasang di HP:** buka websitenya, lalu pilih *Tambahkan ke layar utama* (Android) atau *Bagikan → Tambah ke Layar Utama* (iPhone). Setelah dipasang, buku soal bisa dibuka tanpa internet.

- **Belajar:** tekan *Sembunyikan jawaban*, kerjakan soal, lalu buka jawabannya satu per satu.
- **Mencetak:** tekan *Cetak halaman ini*. Kalau jawaban disembunyikan, yang tercetak hanya lembar soal.
- **Lapor soal yang salah:** buka [Issues](https://github.com/pamancode/chemigo-buku-soal/issues) dan sebutkan kode soalnya (misalnya M-LAV-003).

## Memperbarui soal

Soal diambil dari bank soal ChemiGo, lalu halaman website dibuat ulang:

```bash
python3 tools/ambil_soal.py ../chemigo/assets/bank-soal.js
python3 tools/build.py
```

## Struktur file

| File | Isi |
|---|---|
| `index.html` | Sampul dan daftar isi |
| `bab-1.html` – `bab-4.html` | Soal per bab |
| `sumber.html` | Buku acuan, cara soal dibuat, catatan untuk guru |
| `data/soal.json` | 600 soal (diambil dari ChemiGo) |
| `tools/build.py` | Pembuat halaman website |
| `tools/ilustrasi.py` | Gambar sampul dan pembuka bab (digambar dengan kode) |
| `tools/ikon.py` | Pembuat ikon aplikasi dari logo ChemiGo |
| `manifest.webmanifest`, `sw.js` | Supaya bisa dipasang di HP dan dibuka tanpa internet |
| `ikon/` | Ikon aplikasi |
| `tools/ambil_soal.py` | Pengambil soal dari ChemiGo |
| `assets/` | Tampilan dan tombol |

## Lisensi

MIT. Lihat [LICENSE](LICENSE).
