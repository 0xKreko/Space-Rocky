# SpaceRocky — Handoff Aset

**Kreko (@0xKreko)** · rev 4 · 10 Agustus 2026 · *disesuaikan dengan redesign pixel art*

> **Yang berubah dari rev 3:** game sekarang **pixel art** (buffer 480×270). Seluruh arahan "cartoon vector 2048 px" di rev 3 sudah tidak berlaku. Daftar asetnya juga menyusut drastis — banyak hal ternyata lebih baik tetap di kode.

---

## Kenapa rencana AI di rev 3 tidak bisa dipakai lagi

Di rev 1 saya menulis sendiri: *model image tidak bisa membuat pixel art yang benar — mereka meniru tampilannya tapi grid-nya berantakan dan tidak konsisten antar-gambar.* Waktu itu saya pakai alasan itu untuk **menolak** pixel art.

Bos lalu memilih pixel art. Peringatan itu tetap berlaku, jadi konsekuensinya: **jalur AI untuk sprite gugur.**

Tapi ini kabar baik, bukan buruk. Sprite pixel art di game ini **sangat kecil** — kapal cuma 22×11 piksel, musuh 19×9. Menggambar 22×11 piksel itu pekerjaan menit, bukan jam. Yang di rev 3 butuh AI karena ilustrasi 2048 px terlalu mahal digambar tangan, sekarang justru **lebih cepat digambar tangan daripada mengurus AI**.

**Rekomendasi baru: bos gambar semuanya sendiri. AI cuma untuk satu aset lembut — latar nebula.**

---

## Yang TIDAK perlu digambar sama sekali

Sudah jalan di kode dan hasilnya sudah konsisten dengan gaya piksel. Menggantinya dengan aset justru menambah kerja tanpa menambah kualitas:

| Elemen | Status |
|---|---|
| Ledakan & percikan | Partikel di kode |
| Kapsul power-up | Digambar di kode (kotak + glyph senjata) |
| Proyektil | Digambar di kode |
| Nyala thruster | Digambar & dianimasikan di kode |
| Seluruh HUD | Bingkai avatar, bar nyawa, glyph senjata, pip amunisi, pip musuh, ikon suara |
| Joystick & tombol tembak | Di kode |
| Font angka `+100 PTS` | Font piksel 3×5 buatan kode |
| Garis arus & bintang latar | Di kode |
| Planet dekoratif | **Dihapus** dari versi piksel |

Semua itu ada di rev 3 sebagai permintaan aset. Sekarang coret.

---

# 1 · YANG BOS GAMBAR

**Format seragam:** PNG transparan · **ukuran piksel persis seperti tabel** (jangan lebih besar lalu diperkecil — hasilnya jadi buram) · tanpa anti-aliasing, tanpa gradien halus, tanpa drop shadow · hanya warna dari palet di bawah.

| # | Aset | Ukuran | Isi |
|---|---|---|---|
| 1 | `ship_idle` | **22 × 11 px** | Kapal hadap KANAN, badan lurus. Rocky terlihat di kokpit, moncong senjata di depan kanan, nozzle di belakang kiri |
| 2 | `ship_dead` | 22 × 11 px | Versi pecah/terkoyak. Opsional |
| 3 | `foe_idle` | **19 × 9 px** | Kapal musuh hadap KIRI, kokpit kubah gelap, sirip menyapu ke belakang |
| 4 | `rock_small` | **12 × 12 px** | Gem Seismic bersudut, plum gelap, faset datar |
| 5 | `rock_mid` | **18 × 18 px** | Sama, siluet berbeda |
| 6 | `rock_large` | **28 × 28 px** | Sama, siluet paling kasar |
| 7 | `rift_01` … `rift_06` | **160 × 160 px** ×6 | Satu putaran penuh piringan akresi. Inti hitam ⌀26 px di tengah, piringan bercahaya ⌀156 px — **hampir bulat, bukan lonjong** |

Itu saja. **Tujuh berkas** (plus 5 frame rift tambahan), semuanya kecil.

### Aturan yang menentukan berhasil/gagal

**Arah.** Kapal & proyektil pemain **KANAN**. Musuh **KIRI**. Tidak ada versi cermin — saya tidak pernah membalik kapal.

**Poros.** Objek harus berada tepat di tengah kanvasnya. Kemiringan kapal saya lakukan dengan memutar sprite di sekitar titik tengah; kalau gambarnya melenceng, miringnya jadi mengayun, bukan mengangguk.

**Ukuran rift tidak boleh dikecilkan.** Cincin peringatan sudah dihapus atas keputusan bos, jadi **piringan akresi adalah satu-satunya peringatan** sebelum mati. Piringan harus benar-benar selebar radius bahayanya (⌀156 px) dan hampir bulat. Kalau digambar kecil atau pipih, pemain akan mati oleh sesuatu yang tak terlihat.

**Batu tidak perlu versi rusak.** Warnanya saya pucatkan di kode seiring nyawanya menipis. Gambar satu kondisi utuh saja per ukuran.

### Palet — 12 warna, jangan keluar dari sini

| Peran | Hex | | Peran | Hex |
|---|---|---|---|---|
| Outline gelap | `#2A1D24` | | Merah musuh | `#9E2F2A` |
| Lambung terang | `#D6CDD2` | | Merah tua musuh | `#5B1B18` |
| Lambung bayangan | `#9E8B92` | | Merah tengah | `#6E2320` |
| Kaca kokpit | `#7BC8E1` | | Crimson bahaya | `#C0302A` |
| Plum (Rocky) | `#825A6D` | | Putih | `#ECECEC` |
| Emas (thruster, energi) | `#E9C46A` | | Plum gelap (batu) | `#5A3D49` |

Latar mainnya `#0A0512` → `#1B0C33`, jadi lambung kapal harus **terang** supaya pemain selalu tahu posisinya.

### Uji sebelum kirim

Buka gambarnya pada ukuran aslinya, lalu perbesar 3× dengan **nearest neighbor** (di Photoshop: Image Size → Nearest Neighbor). Itu persis yang dilakukan game. Kalau tepinya buram atau ada warna di luar palet, berarti masih ada anti-aliasing yang harus dimatikan.

### Nama berkas

`ship_idle.png` · `ship_dead.png` · `foe_idle.png` · `rock_small.png` · `rock_mid.png` · `rock_large.png` · `rift_01.png` … `rift_06.png`

---

# 2 · SATU-SATUNYA PROMPT AI — latar nebula

Ini aset lembut dan besar, jadi presisi piksel tidak penting. Generate besar, saya yang perkecil dan kuantisasi ke palet.

```
A seamless horizontally tileable deep space background for a retro pixel game.
Very dark plum-purple to near-black void, a subtle band of deeper violet across
the middle, a few faint wispy nebula clouds in muted plum and indigo. Extremely
dark and very low contrast, almost empty — it must sit far behind bright
foreground sprites and never compete with them.

no stars, no text, no letters, no watermark, no characters, no ships, no planets,
no foreground objects, no vignette.
Wide image, 2560x1440.
```

> **Tanpa bintang** — bintang dan garis arusnya sudah dibangkitkan di kode supaya bisa bergerak. Kalau AI menambahkan bintang, mereka akan diam sementara yang di kode bergerak, dan itu terlihat salah.

---

# 3 · URUTAN

1. **`ship_idle`** — memblokir semuanya
2. **`rift_01`…`06`** — mekanik andalan, dan satu-satunya peringatan bagi pemain
3. **`rock_small` · `rock_mid` · `rock_large`**
4. **`foe_idle`**
5. `ship_dead` · latar nebula

Coding jalan paralel pakai placeholder piksel yang sudah ada di prototipe, jadi bos tidak perlu mengirim sekaligus — kirim satu per satu, langsung saya pasang.

---

# 4 · MENYUSUL, BELUM SEKARANG

Belum ada di game, jadi jangan digambar dulu — bentuknya bisa berubah setelah kita main-uji:

- **Musuh kecil** yang keluar dari rift
- **Boss** kapal perang
- **Modul senjata** yang menempel di kapal (Turret / Cannon / Shotgun) — sekarang masih glyph di kode
- **Layar Intro Guide**

Catatan: senjata ketiga sekarang bernama **Shotgun** (5 pelet per tembakan), bukan "Missile" seperti di rev 3.
