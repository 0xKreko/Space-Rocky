# SpaceRocky — Dokumen Serah Terima

**Dari:** Kreko ([@0xKreko](https://x.com/0xKreko)) · **Tanggal:** 10 Agustus 2026
**Untuk:** developer yang melanjutkan pengembangan
**Status:** prototipe mekanik selesai & terverifikasi · aset seni, port produksi, dan fitur claim belum dikerjakan

> Dokumen ini berdiri sendiri. Kamu tidak perlu bertanya apa pun untuk mulai bekerja — konsep, seluruh keputusan desain **beserta alasannya**, angka-angka tuning, dan daftar kerja ada di sini.

---

# 1 · Apa ini

**SpaceRocky** adalah game arcade tembak-menembak luar angkasa berbasis web, dimainkan di browser HP, dibintangi **Rocky** — maskot **Seismic**.

**Seismic** adalah blockchain Layer 1 yang fokus pada privasi (EVM-compatible, memakai TEE bukan ZK, misinya *"encrypt all chains"*). Kreko adalah pembangun komunitasnya, dan game ini adalah karya komunitas — bukan produk resmi Seismic.

Satu ronde berlangsung **90–120 detik**. Pemain menerbangkan pesawat Rocky ke kanan menembus medan asteroid, menembak musuh, menghindari lubang hitam, dan mengumpulkan poin.

## Tujuan produk — kenapa game ini ada

Ini bagian yang paling menentukan banyak keputusan desain, jadi baca ini dulu:

Game ini adalah **umpan kampanye untuk peluncuran di X (Twitter)**. Alurnya:

1. Komunitas Seismic melihat pengumuman peluncuran di X
2. Mereka klik tautan, main langsung di browser HP — **tanpa install, tanpa daftar**
3. Kalau menang, mereka bisa **klaim banner** bergambar foto profil Discord mereka
4. Mereka membagikan banner itu ke X, mengutip pengumumannya

Konsekuensi yang mengikat pekerjaan kita:

| Kenyataan | Konsekuensi teknis |
|---|---|
| Dibuka dari tautan X, di HP, pakai data seluler | **Anggaran bundle < 5 MB.** Loading > 5 detik = pemain kabur |
| Dibuka di in-app browser X (bukan Chrome/Safari penuh) | API terbatas; jangan mengandalkan fitur browser eksotis |
| Pemain datang buta, nol pengalaman sebelumnya | Aturan yang mematikan harus diajarkan **sebelum** kematian pertama |
| Hasilnya untuk di-screenshot & dibagikan | Skor & banner harus enak dipandang di feed |

---

# 2 · Konsep game

## Referensi

Acuannya adalah **"Project Laser"** — minigame arcade tersembunyi di layar *Maintenance Break* Brawl Stars. Dua rekaman layarnya ada di root working folder.

> **Catatan hak cipta yang wajib dipatuhi.** Mekanik game tidak dilindungi hak cipta, jadi meniru *cara mainnya* aman. Yang **tidak** aman: sprite, karakter, tata letak HUD persis, dan teks aslinya — semua itu IP Supercell. Semua yang kita buat harus di-reskin total, bukan ditiru garis per garis. Pembedahan lengkapnya ada di `docs/01-REVERSE-ENGINEERING.md`.

## Alur satu ronde

```
[Intro Guide]  ->  [Main]  ->  [Menang / Kalah]  ->  [Klaim banner]  ->  [Bagikan ke X]
   belum ada       jalan        jalan               belum ada          belum ada
```

## Aturan main

**Menang:** hancurkan **12 musuh**.

**Kalah:** salah satu dari dua ini —
- Nyawa lambung habis (12 segmen)
- **Tersedot rift** (lubang hitam) — mati seketika, tanpa peduli sisa nyawa

**Kontrol:** joystick virtual di kiri (seret di mana saja di separuh kiri), tombol tembak di kanan bawah. Desktop: `WASD`/panah + `Spasi`.

## Isi dunia

| Entitas | Perilaku |
|---|---|
| **Kapal pemain** | Selalu menghadap **kanan**, tidak pernah berbalik. Miring naik/turun mengikuti kecepatan vertikal |
| **Batu (gem Seismic)** | Melayang dari kanan ke kiri. Tiga kelas ukuran dengan nyawa berbeda. Menabraknya = kena damage |
| **Musuh** | Masuk dari kanan, bergerak zigzag, **membidik ke arah pemain** saat menembak. Nyawa 3 |
| **Rift (lubang hitam)** | Melayang dari kanan ke kiri. Punya sumur gravitasi yang menarik pemain. Intinya mematikan seketika |
| **Kapsul senjata** | Jatuh dari musuh yang mati. Mengganti senjata untuk sejumlah tembakan |

## Tiga senjata

| Senjata | Amunisi | Cooldown | Isi tiap tembakan |
|---|---|---|---|
| **Turret** (dasar) | tak terbatas | 0,14 dtk | 1 peluru kecil, damage 1 |
| **Cannon** | 10 tembakan | 0,40 dtk | 1 tembakan berat, damage 3, **menembus batu** |
| **Shotgun** | 14 tembakan | 0,26 dtk | **5 pelet** menyebar, damage 1 masing-masing |

Habis amunisi → otomatis kembali ke Turret.

---

# 3 · Keputusan desain yang sudah terkunci

**Ini bagian terpenting di dokumen ini.** Setiap keputusan di bawah sudah melewati diskusi dan sebagian sudah diuji. Alasannya disertakan supaya kamu tidak tidak sengaja membatalkannya. Kalau mau mengubah salah satunya, silakan — tapi baca dulu alasannya.

### 3.1 Rift membunuh seketika, tanpa cincin peringatan

Di game referensi, rift cuma memuntahkan musuh dan bisa dilewati begitu saja — saya sudah verifikasi ini dengan melacak posisi pemain melewati rift di rekaman. Instant-death adalah **tambahan Kreko**, bukan salinan.

Karena instant-death di tengah layar penuh bahaya bisa terasa curang, mekaniknya diberi tiga pengaman:

1. **Sumur gravitasi bertahap** — masuk area luar = ditarik pelan, makin dalam makin kuat
2. **Titik tanpa balik** — dikalibrasi tepat di titik tarikan melampaui daya dorong kapal. Lewat garis itu memang habis, dan itulah momen dramatisnya
3. **Rift lahir dari luar layar** dan melayang mendekat, jadi tidak pernah muncul mendadak di badan pemain

Kreko lalu memutuskan **cincin peringatan visual dihapus**.

> ⚠️ **Konsekuensi yang tidak boleh dilanggar:** karena cincin dihapus, **piringan akresi adalah satu-satunya peringatan** yang didapat pemain. Piringan itu **harus selebar radius bahayanya** (⌀156 px di ruang buffer) dan hampir bulat, bukan pipih. Kalau sprite rift nanti digambar kecil atau lonjong, pemain akan mati oleh sesuatu yang tidak terlihat.
>
> **Patokan terukur:** pemain yang **diam total** harus mendapat **±1,4 detik** antara mulai tertarik dan mati. Kalau setelah aset masuk angkanya jauh lebih pendek, berarti sprite rift-nya salah ukuran.

### 3.2 Tembakan satu per tekan — tidak bisa ditahan

Menahan tombol tidak menghasilkan apa-apa; harus lepas dulu. **Terverifikasi:** tahan 3 detik penuh → 1 peluru; ketuk 5× → 5 peluru.

**Kenapa:** menahan tombol membuat game menang sendiri dan menghapus semua keputusan pemain. Efek sampingnya bagus — senjata jadi soal *isi tiap tembakan*, bukan kecepatan spam, sehingga ketiga senjata punya alasan untuk dipilih.

### 3.3 Batas senjata memakai amunisi, bukan waktu

Mode waktu sempat dibangun lalu **dihapus atas keputusan Kreko**. Jangan dihidupkan lagi tanpa alasan kuat.

**Kenapa amunisi menang** (angka dari pengujian):

| | Amunisi | Waktu |
|---|---|---|
| 4,8 detik menghindar tanpa menembak | **10 → 10** | — |
| 2,9 detik menghindar tanpa menembak | — | **14 → 11,1 dtk** |

Jam mencuri senjata saat pemain sedang menghindari rift, padahal dia tidak melakukan kesalahan apa pun. Amunisi hanya berkurang oleh keputusan pemain sendiri. Ditambah: tembakan sudah satu-per-tekan, jadi satu tekan = satu pip hilang, sebab-akibatnya langsung terbaca. Dan pip tidak butuh teks.

### 3.4 Kapal selalu menghadap kanan

Tidak pernah flip, tidak pernah berputar penuh. Menembak selalu ke depan.

**Kenapa:** menyederhanakan pengarahan tembakan di kontrol sentuh, dan **memangkas daftar aset** — tidak perlu versi cermin sama sekali.

Kemiringan naik/turun **dihitung di kode**, bukan digambar: sudut kontinu −17°…+17° diambil dari kecepatan vertikal lalu dihaluskan tiap frame. Artinya cukup **satu sprite lurus** untuk seluruh rentang gerak.

### 3.5 Nol teks di area main

Semua informasi berupa ikon: bingkai avatar, bar nyawa 12 segmen, glyph senjata, pip amunisi, pip musuh tersisa, ikon suara. Ini mencocoki referensi, yang area mainnya juga tanpa teks.

**Satu pengecualian yang disetujui:** popup skor `+100 PTS` dan angka skor total, digambar memakai **font piksel 3×5 buatan sendiri** di dalam kode. Umpan balik skor memang diinginkan; label UI tidak.

### 3.6 Semua teks di dalam game berbahasa Inggris

Aturan berdiri. Overlay menang/kalah, tombol, dan semua tulisan yang dilihat pemain: **Inggris**. Dokumen dan panel diagnosa di sekitar prototipe boleh bahasa Indonesia karena bukan bagian dari game.

### 3.7 Latar bertempo tetap

Garis-garis arus **tidak boleh** bereaksi pada gerak kapal. Sempat dibuat begitu lalu **ditolak Kreko**. Terverifikasi: hanyut per frame **46,154 identik** saat diam, dorong kanan, dan dorong kiri.

Alpha-nya sengaja rendah (0,07 / 0,11 / 0,16) dan warnanya ungu-dingin, supaya **tidak pernah tertukar dengan peluru musuh** yang merah terang. Ini keluhan nyata yang sudah diperbaiki — jangan dinaikkan lagi tanpa mengecek ulang keterbacaan peluru.

### 3.8 Orientasi landscape

Dengan overlay "putar HP kamu". Lihat §7 untuk jebakan iOS-nya.

---

# 4 · Angka tuning

Semua dalam satuan **piksel buffer** (480×270), bukan piksel layar. Ada di bagian atas `<script>` di `docs/blackhole-mockup.html`.

## Render

| Konstanta | Nilai | Arti |
|---|---|---|
| `PW` × `PH` | 480 × 270 | Resolusi buffer piksel |
| `SCALE` | 3 | Perbesaran ke layar (1440×810), nearest-neighbor |

## Kapal

| Konstanta | Nilai |
|---|---|
| `THRUST` | 500 px/dtk² |
| `DRAG` | 3,0 (peluruhan eksponensial) |
| `WIND` | 40 px/dtk² ke kiri — 8% dari daya dorong, memberi rasa melawan arus |
| `MAX_TILT` | 17° |
| `TILT_REF` | 100 px/dtk — kecepatan vertikal yang memicu kemiringan penuh |
| `TILT_SNAP` | 9 — makin besar makin responsif |
| `HP_MAX` | 12 segmen |
| `INVULN` | 0,9 dtk kebal setelah kena |

## Rift

| Konstanta | Nilai |
|---|---|
| `R_CORE` | 13 px — radius mematikan |
| `R_NORET` | 36 px — titik tanpa balik |
| `R_WELL` | 78 px — tepi sumur gravitasi |
| `RIFT_DRIFT` | 21 px/dtk ke kiri |
| `MAX_HOLES` | 3 bersamaan |
| `HOLE_GAP_Y` | 70 px jarak vertikal minimum antar rift |

`PULL_MAX` **dihitung**, tidak diketik manual — dikalibrasi supaya tarikan tepat sama dengan `THRUST` di `R_NORET`. Itulah yang membuat garis itu benar-benar titik tanpa balik. Jangan diganti jadi angka mati.

## Batu

| Kelas | Radius | Nyawa | Damage | Peluang muncul | Terukur (2.002 sampel) |
|---|---|---|---|---|---|
| Kecil | 5 px | 2 hit | 1 segmen | 45% | 45,2% |
| Sedang | 8 px | 4 hit | 1 segmen | 35% | 35,3% |
| Besar | 13 px | 7 hit | 2 segmen | 20% | 19,5% |

## Drop kapsul senjata

| Konstanta | Nilai |
|---|---|
| `BASE_DROP` | 0,18 |
| `DROP_MIN_GAP` | 3 kill — jarak minimum antar kapsul, mencegah menggerombol |
| `DROP_PITY` | 6 kill — jaminan kalau kering, mencegah ronde tanpa kapsul |

**Terukur dari 12 ronde penuh:** rata-rata **2,75 kapsul per ronde**, rentang 2–4, **nol ronde tanpa kapsul**. Ini sengaja langka — kapsul harus terasa berharga.

## Poin

Batu kecil **25** · sedang **50** · besar **100** · musuh **250** · bonus lambung **50 × segmen tersisa** saat menang.

## Arus latar

| Lapis | Jumlah | Kecepatan | Panjang | Alpha |
|---|---|---|---|---|
| Jauh | 26 | 30 px/dtk | 3–7 px | 0,07 |
| Tengah | 20 | 52 px/dtk | 6–13 px | 0,11 |
| Dekat | 12 | 82 px/dtk | 10–20 px | 0,16 |
| Nebula | — | 10 px/dtk | — | — |

---

# 5 · Arsitektur prototipe

**Satu berkas HTML, 51 KB, nol dependensi.** Buka langsung di browser.

Kenapa satu berkas: supaya siapa pun bisa membukanya tanpa `npm install`, tanpa server, tanpa build. Untuk sebuah prototipe yang tugasnya mengambil keputusan desain, itu jauh lebih berharga daripada struktur yang rapi.

## Bagian-bagiannya

| Bagian | Catatan |
|---|---|
| **Buffer piksel** | Semua digambar ke canvas 480×270, lalu di-blit ke layar 3× dengan `imageSmoothingEnabled=false`. Ini yang membuat pikselnya asli, bukan gambar halus yang dikaburkan |
| **Sprite** | `bake(rows, palette)` mengubah larik string jadi canvas kecil. Kapal & musuh dibuat begini |
| **Font piksel** | `FONT` 3×5 + `drawText()`. Dipakai popup skor dan angka skor |
| **Audio** | **Disintesis Web Audio saat itu juga** — osilator untuk nada, noise ber-bandpass untuk ledakan. Nol berkas audio. `AudioContext` dibuat pada gestur pertama (syarat iOS) |
| **Latar nebula** | Aset Kreko, diperkecil ke 480×270, ditanam sebagai data URI 2,6 KB. **Diulang secara cermin** — petak berikutnya digambar terbalik, jadi sambungannya mustahil terlihat. Asetnya tidak perlu seamless |
| **Loop** | rAF dengan **watchdog**: kalau halaman terlihat tapi tidak ada frame > 400 ms, loop dinyalakan ulang. Kalau tab disembunyikan, dibiarkan berhenti |

## Hook diagnosa

Ada beberapa fungsi `window.__*` di dekat bagian bawah skrip (`__state`, `__step`, `__equip`, `__aim`, `__heal`, `__place`, `__streakSum`, `__weapState`). Itu dipakai untuk pengujian otomatis — misalnya `__step(n, ms)` memajukan frame secara deterministik.

**Semua angka "terukur" di dokumen ini berasal dari hook itu.** Berguna untuk regression test; **buang saat build produksi.**

---

# 6 · Aset

## Sudah ada

Semuanya di `docs/Assets/`, semua 1792×1008:

| Berkas | Status |
|---|---|
| `grok-image-674bdf9f….jpg` | **Terpakai.** Nebula ungu-dingin — inilah yang ada di prototipe |
| `0a25c8b4….jpg` | Cadangan. Varian lebih mauve, dither lebih kentara |
| `grok-video-45d10ec4….mp4` | Belum dipakai. Versi beranimasi dari nebula terpakai |
| `grok-video-2c9f43ef….mp4` | Belum dipakai. Versi beranimasi varian kedua |

**Cara pemasangannya:** aset diperkecil ke 480×270 (persis ukuran buffer), diekspor JPEG jadi **2,6 KB**, lalu ditanam sebagai data URI di dalam HTML. Mengganti ke varian cadangan tinggal mengulang langkah itu dan menukar string `BG_SRC`.

> **Video sengaja tidak dipakai.** Tiga alasan: 895 KB vs 2,6 KB; nebulanya sudah bergerak sendiri sehingga bentrok dengan guliran di kode dan jadi gerak ganda; dan video tidak bisa dicerminkan untuk pengulangan tak terbatas, jadi loop 6 detiknya akan terasa berulang. Simpan untuk layar judul atau Intro Guide, di mana pengulangan tidak jadi masalah.

## Menyusul dari Kreko

Spesifikasi lengkap ada di `docs/02-ASSET-HANDOFF-PROMPTS.md`. Ringkasnya — **PNG transparan, ukuran piksel persis, tanpa anti-aliasing, palet 12 warna terkunci**:

| Berkas | Ukuran | Prioritas |
|---|---|---|
| `ship_idle` | 22 × 11 px | **Memblokir semuanya** |
| `rift_01`…`rift_06` | 160 × 160 px | Tinggi — satu-satunya peringatan pemain |
| `rock_small` / `rock_mid` / `rock_large` | 12/18/28 px | Tinggi |
| `foe_idle` | 19 × 9 px | Sedang |
| `ship_dead` | 22 × 11 px | Rendah, opsional |

## Sengaja tetap di kode — jangan diganti aset tanpa alasan

Ledakan & percikan · kapsul power-up · proyektil · nyala thruster · seluruh HUD · joystick & tombol tembak · font angka · garis arus & bintang.

Semua sudah konsisten dengan gaya piksel dan bisa di-tune lewat angka. Menggantinya dengan sprite justru menambah kerja tanpa menambah kualitas.

## Kenapa aset digambar tangan, bukan AI

Model image **tidak bisa membuat pixel art yang benar** — mereka meniru tampilannya tapi grid-nya berantakan dan tidak konsisten antar-gambar. Untungnya sprite di game ini sangat kecil (kapal 22×11 px), jadi menggambar tangan justru **lebih cepat** daripada mengurus AI. AI hanya dipakai untuk latar nebula, di mana presisi piksel tidak penting.

---

# 7 · Jebakan yang sudah teridentifikasi

Ini bukan teori — sebagian sudah ditemui, sebagian dianalisis dari kondisi nyata.

### 🔴 iOS tidak bisa dikunci landscape

Android bisa lewat Fullscreen API + `screen.orientation.lock()`. **iOS Safari tidak bisa sama sekali**, dan in-app browser X lebih terbatas lagi.

Satu-satunya jalan: overlay "putar HP kamu" yang muncul saat portrait. Belum dibuat.

### 🔴 Foto profil Discord bisa merusak kanvas banner

Menggambar gambar lintas-domain ke `<canvas>` bisa **mencemari** kanvas, membuat `toDataURL()` melempar `SecurityError` — artinya tombol download dan copy banner **rusak total**.

Prototipe sudah menyiapkan alat ujinya: ada kolom URL di bawah canvas, tempel URL gambar apa pun dan lihat apakah masuk ke slot avatar. Kalau ditolak, slot otomatis kembali ke placeholder.

> **Uji ini di minggu pertama, bukan minggu terakhir.** Kalau kena, solusinya proxy kecil di Netlify Function.

### 🟠 Anggaran bundle < 5 MB

Menutup opsi Godot web export (WASM 20–40 MB) dan Unity WebGL. Prototipe saat ini 51 KB — pertahankan disiplin itu saat aset masuk. Pakai texture atlas.

### 🟠 Risiko IP Supercell

Sudah dibahas di §2. Reskin total, jangan tiru garis per garis.

### 🟡 Izin brand Seismic

Penggunaan Rocky + logo untuk peluncuran resmi perlu dikonfirmasi ke pihak Seismic **sebelum** launch, bukan sesudah. Ini tugas Kreko.

### 🟡 Prinsip desain yang disepakati

> **Sebuah aturan hanya terasa tidak adil kalau kamu menemukannya dengan cara mati.**

Tiga aturan saat ini gagal uji itu dan **wajib** diajarkan lewat Intro Guide sebelum kematian pertama:
1. Rift membunuh seketika
2. Tembakan tidak bisa ditahan
3. Kapsul senjata itu sementara

---

# 8 · Fitur klaim banner

Belum dibangun. Ini spesifikasinya.

**Alur:** menang → login Discord → banner dirender dengan foto profil & nama pemain → download / copy / bagikan ke X.

**Aset banner akan dibuat Kreko dan diserahkan menyusul.**

## Kabar baik: pipeline-nya sudah ada, dan sudah ikut di paket ini

Project lama Kreko punya alur yang **secara struktur identik** dengan yang kita butuhkan. Dua berkasnya sudah disalin ke sini supaya kamu tidak perlu mencarinya:

| Berkas | Isi |
|---|---|
| `docs/reference/seismic-explained.html` | Implementasi lengkapnya. Cari blok Discord OAuth dan konstanta `CERT_POS` |
| `docs/reference/seismic-session-memory.md` | Catatan kerja: `CLIENT_ID`, `GUILD_ID`, daftar role Magnitude, konfigurasi redirect URI, dan posisi field sertifikat |

Yang sudah selesai di sana dan bisa langsung kamu pakai ulang:

- **Discord OAuth** (implicit flow), gating berdasarkan keanggotaan server Seismic, membaca role tertinggi sebagai tier
- **Artwork + field dinamis** — teks di-overlay memakai konstanta persentase, jadi posisi field bisa digeser tanpa ekspor ulang gambar. Pola ini yang akan dipakai untuk menaruh nama & foto profil di banner
- **Aksi keluaran** — html2canvas → Download · Copy ke clipboard (`ClipboardItem`) · **Share on X** dengan hashtag, tag `@SeismicSys`, kredit `@0xKreko`

**Port pola ini, jangan bangun ulang.** Bagian tersulitnya — registrasi redirect URI di portal Discord, kuirks ekspor kanvas, format share X — sudah beres di sana.

> **Soal ID Discord di berkas itu.** `CLIENT_ID` dan `GUILD_ID` memang tertulis apa adanya di dalam HTML. Itu bukan kebocoran: pada OAuth *implicit flow*, keduanya wajib terlihat di sisi klien dan bisa dibaca siapa pun yang membuka halamannya. Halaman itu sendiri sudah pernah tayang publik. Yang **tidak** boleh ikut ke mana pun adalah client secret — dan memang tidak ada di sini, karena alur ini tidak memakainya.
>
> Satu hal yang perlu dilakukan saat deploy: **daftarkan redirect URI produksi SpaceRocky** di Discord Developer Portal (OAuth2 → Redirects). Kalau tidak persis sama dengan URL yang dipakai, login akan gagal tanpa pesan yang jelas.

## Tingkat verifikasi

Keputusan Kreko: **honor system, tapi dibangun agar bisa dinaikkan.**

Discord OAuth tetap wajib — itu yang memberi foto profil **sekaligus** memvalidasi keanggotaan komunitas Seismic. Yang ditunda adalah verifikasi *"benar-benar menang atau tidak"*.

Alasannya: nama dan foto pemain tercetak di banner, jadi mereka mem-posting atas nama sendiri; hadiahnya sosial, bukan uang; audiensnya komunitas sendiri.

> **Yang harus kamu lakukan:** taruh seluruh proses klaim di **balik satu pintu fungsi**. Hari ini pintu itu menjawab sendiri di browser. Kalau nanti ada penyalahgunaan, isinya diganti panggilan ke Netlify Function yang menandatangani hasil ronde — tanpa membongkar apa pun. Biayanya ±1 jam sekarang, dibanding 2 hari kalau harus dibongkar belakangan.

---

# 9 · Daftar kerja

Diurutkan. Yang di atas memblokir yang di bawah.

## Tahap 1 — Fondasi

| # | Tugas | Catatan |
|---|---|---|
| 1.1 | **Putuskan stack** | Rekomendasi awal: Phaser 3 + TypeScript + Vite. **Tapi** prototipe vanilla canvas ini sudah jalan penuh dan cuma 51 KB — melanjutkannya juga sah. Pilih sadar, jangan port karena refleks |
| 1.2 | Pecah prototipe jadi modul | Satu berkas sudah mentok. Pisahkan entitas, sistem, render, audio |
| 1.3 | Pipeline aset | Loader sprite + texture atlas, siap menerima PNG dari Kreko |
| 1.4 | **Overlay rotasi landscape** | Jebakan iOS. Kerjakan lebih awal |
| 1.5 | **Uji CORS avatar Discord** | Jebakan kanvas. Kerjakan lebih awal |

## Tahap 2 — Konten yang belum ada

| # | Tugas | Catatan |
|---|---|---|
| 2.1 | **Intro Guide** | Wajib. Harus mengajarkan 3 aturan di §7. Bahasa Inggris, dan karena area main nol teks, ini harus jadi layar sendiri atau panel bergambar |
| 2.2 | Musuh kecil dari rift | Ada di referensi, belum ada di prototipe. Rift saat ini cuma bahaya, belum spawner |
| 2.3 | Boss | Kapal perang besar, fase akhir |
| 2.4 | Struktur gelombang | Referensi naik bertahap: meteor → rift → musuh → boss. Prototipe sekarang spawn datar |
| 2.5 | Modul senjata menempel di kapal | Sekarang cuma glyph di HUD; di referensi turret-nya berganti bentuk di badan kapal |

## Tahap 3 — Rasa & polesan *(fokus utamamu)*

| # | Tugas | Catatan |
|---|---|---|
| 3.1 | **Sound design** | Sekarang 13 aksi bersuara, semua disintesis. Boleh diperkaya atau diganti aset — tapi **pertahankan disiplin ukurannya** |
| 3.2 | **Visual effect** | Screen shake sudah ada tapi kasar. Belum ada: hit-stop, chromatic aberration saat kena, trail proyektil, squash-stretch |
| 3.3 | **Polesan UI** | HUD fungsional tapi mentah. Transisi antar layar belum ada sama sekali |
| 3.4 | Musik latar | Belum ada. Chiptune loop, perhatikan ukuran |
| 3.5 | Balancing | Semua angka di §4 gampang digeser. Setelah aset masuk, ukur ulang — terutama patokan **1,4 detik peringatan rift** |

## Tahap 4 — Peluncuran

| # | Tugas |
|---|---|
| 4.1 | Fitur klaim banner (§8) |
| 4.2 | Skor & waktu penyelesaian yang layak di-screenshot |
| 4.3 | Deploy Netlify |
| 4.4 | Uji lintas device: iOS Safari, Android Chrome, **in-app browser X** |

---

# 10 · Keputusan yang masih terbuka

1. **Stack produksi** — Phaser atau lanjut vanilla (§9 tugas 1.1)
2. **Leaderboard** — belum diputuskan. Berguna untuk kampanye, tapi menambah backend
3. **Musuh kecil & boss** — bentuknya belum final, jadi asetnya sengaja belum digambar
4. **Shotgun mungkin terlalu kuat** — baru naik dari 3 ke 5 pelet, belum di-balance ulang. Kalau terasa dominan, turunkan **amunisinya** (14 → 10), bukan jumlah peletnya, supaya sensasi menyapunya tetap utuh

---

# 11 · Catatan repo & pengiriman

## Yang TIDAK masuk git

| Dikecualikan | Alasan |
|---|---|
| `Reference game Brawlstar (Win).mp4` | **133,8 MB — melebihi batas keras GitHub 100 MB per berkas** |
| `Full gameplay Reference Game BrawlStar (Lose).mp4` | 28 MB, tidak perlu di git |
| `Web for Seismic/` | **1,01 GB**, 912 MB di antaranya `node_modules` (20.232 berkas). Project terpisah, dan **tidak ikut di paket ini** |

> Dua berkas dari project lama itu yang benar-benar berguna — implementasi klaim dan catatan konfigurasinya — sudah **disalin ke `docs/reference/`** (total 80 KB), jadi kamu tidak perlu folder 1 GB-nya sama sekali. Lihat §8.

## Ukuran

Total working folder **±1,19 GB**, tapi **912 MB di antaranya `node_modules` yang bisa dibuat ulang** dari `package.json` dan tidak dibutuhkan siapa pun. Kecualikan itu saat zip → turun ke **±275 MB**.

Ada skrip pembantu: `make-handoff-zip.ps1`.

## Menjalankan prototipe

Klik dua kali `docs/blackhole-mockup.html`. Selesai. Tidak butuh server.

> Nama berkasnya historis — awalnya demo mekanik blackhole, sekarang prototipe game utuh.

---

# 12 · Peta dokumen

| Berkas | Isi |
|---|---|
| `HANDOFF.md` | Dokumen ini |
| `README.md` | Ringkasan singkat + cara jalan |
| `docs/01-REVERSE-ENGINEERING.md` | Pembedahan game referensi, analisis hambatan, log keputusan |
| `docs/02-ASSET-HANDOFF-PROMPTS.md` | Spesifikasi aset untuk Kreko |
| `docs/blackhole-mockup.html` | Prototipe |
| `docs/ref-frames/` | 10 frame kunci dari game referensi |
| `docs/Assets/` | Aset jadi dari Kreko |
| `docs/reference/` | Implementasi klaim dari project lama, untuk di-port (§8) |

---

**Kredit Kreko ([@0xKreko](https://x.com/0xKreko)) harus tetap ada di karya yang dipublikasikan.**
