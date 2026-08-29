# SpaceRocky — Serah Terima Sesi

**Tempel seluruh berkas ini sebagai pesan pertama di sesi baru.**
Terakhir diperbarui: 16 Agustus 2026 (§9 ditambahkan — lihat bagian paling bawah untuk yang terbaru)

---

## Cara pakai

Kamu adalah game developer saya. Saya **Kreko (@0xKreko)**, pembangun komunitas untuk **Seismic** — blockchain L1 fokus privasi. Saya menulis dalam bahasa Indonesia dan mengharapkan balasan bahasa Indonesia. Saya ingin penilaian profesional yang jujur, termasuk penolakan berargumen kalau ide saya lemah — bukan kepatuhan buta.

Working folder: `C:\Users\jonas\Downloads\Project Seismic SpaceRocky`

**Baca dulu dua berkas ini sebelum menjawab apa pun** (berkas ini sendiri adalah konteks proyeknya):
1. `docs/01-REVERSE-ENGINEERING.md` — pembedahan game referensi
2. `docs/blackhole-mockup.html` — prototipe yang bisa dimainkan (satu berkas, 565 KB)

---

## 1 · Apa yang sedang dibangun

**SpaceRocky** — game arcade tembak luar angkasa berbasis web, dimainkan di browser HP, dibintangi **Rocky** (maskot Seismic). Satu ronde 90–120 detik.

Acuannya **"Project Laser"**, minigame arcade tersembunyi di layar *Maintenance Break* Brawl Stars. Dua rekaman ada di root folder. Mekaniknya boleh ditiru; sprite, teks, dan tata letak UI-nya **tidak** — itu IP Supercell.

**Tujuan produk:** ini umpan kampanye peluncuran di X. Orang klik tautan dari X → main langsung di browser HP → menang → klaim banner berfoto profil Discord → bagikan ke X. Konsekuensinya mengikat: **anggaran bundle < 5 MB**, harus jalan di in-app browser X, dan pemain datang buta tanpa pengalaman sebelumnya.

---

## 2 · Keputusan terkunci — jangan dibatalkan tanpa membaca alasannya

| Keputusan | Alasan |
|---|---|
| **Pixel art**, buffer 480×270 diperbesar 3× tanpa penghalusan | Model AI tidak bisa bikin pixel art konsisten; sprite kecil justru cepat digambar tangan |
| **Semua teks di dalam game berbahasa Inggris** | Aturan berdiri |
| **Nol teks di area main** | Informasi jadi ikon. Pengecualian: popup skor & angka skor, pakai font piksel 3×5 buatan kode |
| **Landscape** + overlay putar HP | Mirip referensi. iOS tidak bisa dipaksa landscape — overlay belum dibuat |
| **Rift = mati seketika**, tanpa cincin peringatan | Piringan akresi jadi satu-satunya peringatan. Patokan: pemain diam harus dapat **±1,4 detik** sebelum mati |
| **Tembakan satu per tekan**, tidak bisa ditahan | Menahan bikin game menang sendiri. Terukur: tahan 3 dtk → 1 peluru; ketuk 5× → 5 peluru |
| **Senjata dibatasi amunisi, bukan waktu** | Jam mencuri senjata saat pemain menghindar; amunisi hanya berkurang oleh keputusannya sendiri. Mode waktu sudah dihapus |
| **Kapal selalu hadap kanan**, tak pernah flip | Menyederhanakan tembakan, memangkas separuh daftar aset |
| **Arus latar bertempo tetap** | Sempat dibuat mengikuti input lalu ditolak. Alpha rendah supaya tak tertukar peluru musuh |
| **Prinsip desain** | *Sebuah aturan hanya terasa tidak adil kalau ditemukan dengan cara mati* |

---

## 3 · Kondisi sekarang

Prototipe **jalan penuh dan terverifikasi**: bisa menang dan kalah, 35 sprite, musik, efek suara, skor.

### Angka penting (satuan piksel buffer 480×270)

| | |
|---|---|
| Kapal | **54×28 px** · hitbox r14 · thrust 500 · drag 3,0 · angin kiri 40 · miring ±17° |
| Nyawa | 12 segmen · kebal 0,9 dtk setelah kena |
| Rift | inti 13 · titik tanpa balik 36 · tepi sumur 78 · hanyut 21 px/dtk · maks 3 |
| Batu | kecil r5/2hit/45% · sedang r8/4hit/35% · besar r13/7hit/20% |
| Musuh kecil | 3 nyawa, cepat, **tidak menembak**, 120 poin |
| Musuh sedang | 5 nyawa, lambat, menembak, 250 poin |
| **Boss** | 40 nyawa · **84×60 px** · r28 · tahan di x350 · ayun y 50–220 @38 px/dtk · 1.500 poin |
| **Peringatan boss** | 2,4 dtk · `THE RIFT SENDS ITS KEEPER` · font piksel skala 2× |
| **Gerbang mulai** | segitiga + `PRESS ANYWHERE TO WAKE THE RIFT` (berkedip 0,52 dtk) |
| Volume | BGM **0,20** · chiptune cadangan 0,26 — diturunkan dari 0,42/0,55 karena menutupi SFX |
| **Peluru boss** | damage **3 segmen** (4× kena = mati) · r7 · 118 px/dtk · telegraf 0,55 dtk · jeda 1,5–2,6 dtk |
| Menang | 12 kill **lalu bunuh boss** · bonus lambung 50/segmen |
| **Batas waktu** | **100 dtk**, boss menambah **+30** · bar menipis di tepi atas + angka detik · merah di bawah 15 dtk |
| **Tenggang rift** | 15 dtk pertama tarikan 0,55× naik linier ke 1,0 → bertahan **1,66 dtk** vs 1,28 dtk penuh (+30%) |
| Drop kapsul | 18% + jarak min 3 kill + jaminan 6 kill → **2,75 kapsul/ronde** terukur |
| Isi kapsul | **hanya Shotgun & Missile** — Turret tidak pernah jatuh (senjata dasar) |

### Tiga senjata

| # | Nama | Peluru | Kapal | Kilatan | Amunisi |
|---|---|---|---|---|---|
| 0 | Turret | blaster cepat | normal | `bfx` | tak terbatas |
| 1 | Shotgun | 5 pelet menyebar | normal | `bfx` | 14 |
| 2 | Missile | **roket pengejar** (3,6 rad/dtk) | dengan peluncur | `rfx` | 10 |

Moncong ikut skala kapal 1,35×: blaster di **+22,3, +7,6** (laras bawah), roket di **+26,6, −10,5** (peluncur atas).

**Sorotan senjata baru.** Setiap `equip()` menyalakan `player.newW=1,25 dtk`. Yang berkedip adalah **piksel senjatanya sendiri**: siluet putih sprite kapal digambar ulang tapi di-`clip()` ke kotak `hl` milik senjata itu, jadi hanya laras/peluncur yang menyala — badan kapal tidak ikut. Ikut miring bersama kapal.

| Senjata | Kotak `hl` (koordinat lokal kapal) |
|---|---|
| Turret & Shotgun | `{x:12, y:2, w:15, h:9}` — laras depan-bawah |
| Missile | `{x:6, y:-15, w:24, h:11}` — peluncur di punggung |

Versi pertama memakai kurung sudut di sekeliling senjata dan ditolak Kreko — yang diminta memang senjatanya yang berkedip, bukan penanda di sekitarnya. Versi kedua kotaknya kebesaran dan menelan hidung kapal; angka di tabel itu hasil perapatan.

### Arsitektur

Satu berkas HTML, nol dependensi. Buka langsung di browser. Sprite ditanam sebagai data URI base64. Audio disintesis Web Audio + satu MP3 katalog. Loop rAF dengan watchdog: kalau halaman terlihat tapi tak ada frame >400 ms, loop dinyalakan ulang.

**Hook diagnosa** `window.__*` di dekat bagian bawah skrip: `__state __step __equip __aim __heal __place __spr __shots __mus __weapState __begin __shell __enterShell __exitShell __evalOrient __boss __summonBoss`. Semua angka "terukur" di dokumen berasal dari sini. **Buang saat build produksi.**

**Cangkang layar penuh.** Tombol *Mainkan layar penuh* mengangkat `.stage` jadi lapisan tetap yang mengisi viewport; halaman dokumentasi tetap utuh di belakangnya, dan Esc atau tombol ✕ mengembalikannya. Ukuran kanvas dihitung penuh di CSS — `width:min(100dvw − safe-area, (100dvh − safe-area) × 16/9)` — jadi tidak ada perhitungan tata letak di JS. Jangan diganti `max-height:100%`: di dalam grid dengan baris auto, persentase itu tidak mengikat dan kanvas jadi lebih tinggi dari layar (terukur: 457 px di viewport 400 px).

---

## 4 · Aset

```
docs/Assets/
├─ background/   2 nebula + 2 video (satu nebula sudah tertanam)
├─ enemies/      small.gif · medium.gif · boss.gif
├─ sfx/          tembakan-perbandingan.mp3 + kandidat HeyGen (arsip; yang dipakai opsi B, disintesis)
├─ endscreens/   win-source.jpg/.mp4 · lose-source.jpg/.mp4 (mentah, aset final ada di HTML)
└─ music/        bgm_001..006.mp3 (preview untuk dipilih)
Seismic Game.rar (root) — kapal, meteor, blaster, roket
```

**Sudah dipasang:** kapal 3 frame + varian peluncur roket · meteor 3 kelas × 3 frame · blaster · roket · kilatan moncong · dua musuh × 3 frame · latar nebula · **key art menang & kalah + video boomerang loop** (§5).

**Masih digambar kode:** rift, kapsul power-up, ledakan, seluruh HUD, joystick, tombol tembak, font piksel.

**Ikon senjata — satu sumber, dua tempat.** Tabel `WICON` (12×9 piksel per ikon) dipakai kapsul yang jatuh **dan** glyph HUD lewat `drawIcon()`, jadi bahasa visualnya tidak mungkin berbeda.

| # | Ikon | Bentuk |
|---|---|---|
| 0 | Turret | badan tebal, laras menonjol ke kanan |
| 1 | Shotgun | laras pendek lebar + pelet menyebar |
| 2 | Missile | **rudal miring + jejak asap putus-putus** |

> Ikon rudal sengaja **miring**, bukan tampak samping. Enam bentuk roket mendatar sudah dicoba dan semuanya terbaca sebagai "balok bernub" pada kotak 12 px — begitu juga sprite roket asli di game, yang siluetnya memang persegi. Yang menandai rudal ternyata **jejaknya**, bukan badannya. Bonusnya: karena dua ikon lain mendatar, yang miring ini tak mungkin tertukar.

> Aset AI **tidak dipakai** untuk ikon ini, sejalan dengan keputusan terkunci di §2 — model gambar tidak bisa menghasilkan grid piksel bersih pada ukuran 12 px.

**Font piksel sekarang punya A–Z lengkap** plus `!` dan `-`, `drawText()` menerima parameter skala, dan **lebarnya variabel**.

> ⚠️ `W` dan `M` sengaja **5 piksel**, sisanya tetap 3. Pada 3 piksel W tidak bisa dibedakan dari H — terukur di layar: kata pertama yang dibaca pemain, `WAKE`, terbaca `HAKE`; versi meruncing malah terbaca `VAKE`. Karena semua huruf lama tetap 3 px, jarak angka skor tidak berubah sedikit pun. Dipakai overlay peringatan boss, dan siap dipakai Intro Guide tanpa perlu font DOM sama sekali.

**Kapal diperbesar 40×21 → 54×28 (1,35×)** atas permintaan Kreko supaya lebih terlihat di HP. Sumber aslinya di `Seismic Game.rar` **tidak bisa diekstrak** (tidak ada unrar/7z di mesin ini), jadi dinaikkan dari PNG 40 px lewat dua tahap: **EPX/Scale2x ke 2×** (algoritma khusus pixel art, tepi diagonal utuh) lalu **LANCZOS turun ke 54** — mengecilkan dari gambar besar jauh lebih tajam daripada membesarkan langsung. Kalau nanti sumber RAR-nya bisa dibuka, ulangi dari sana.

> ⚠️ Membesarkan kapal ikut menggeser lima angka lain: hitbox `PLR_R` 11→14, batas dinding 21/12→28/16, jangkar ekor thruster −20→−27, radius pungut kapsul 20→24, dan kedua titik moncong. Kalau ukuran kapal diubah lagi, kelimanya harus ikut — kalau tidak, kapal akan terlihat menembus batu tanpa kena.

**Catatan pemrosesan aset** — semua aset digambar dalam kanvas bersama 1024×622, jadi posisinya bermakna. Skala global `G = 40/725`. GIF musuh tidak punya transparansi — latarnya dihapus dengan **flood fill dari tepi**, bukan color key (kalau color key, mata putih karakter ikut berlubang). GIF 36 frame sebenarnya cuma **3 pose**; sisanya pengulangan.

---

## 5 · Yang baru diputuskan, belum selesai

**Layar menang & kalah — SUDAH DIPASANG (16 Agustus 2026).** Kreko generate 2 gambar + 2 video dari prompt di `docs/03-END-SCREENS.md` (landscape, Rocky sepertiga kiri, sisi kanan lapang untuk teks). Sumber mentah di `docs/Assets/endscreens/*-source.{jpg,mp4}`.

Masalah yang ditemukan dan solusinya:
- **Video AI tidak loop mulus** — geraknya (dorongan kamera, bara melayang) monoton, tidak pernah kembali ke posisi awal. Diverifikasi lewat pencarian titik loop internal: pasangan frame termirip selalu di jarak minimum yang diizinkan, bukan siklus asli → **tidak ada loop gratis tersembunyi**.
- **Crossfade gagal** — PSNR ujung-ke-awal cuma 11–20 dB (beda jelas, bukan identik) karena level zoom berubah sepanjang klip. Dissolve tidak bisa menyembunyikan lompatan zoom.
- **Solusi: boomerang** (maju lalu mundur digabung satu berkas, `ffmpeg reverse+concat`). Titik sambung matematis identik karena frame terakhir mundur = frame pertama maju. PSNR naik ke **29,6 (menang) / 35,8 (kalah)** — di atas 30 dB dianggap identik visual.
- **Ukuran mentah video (2,7+3,8 MB) hampir menghabiskan sisa anggaran (4,45 MB).** Dikompresi ke 480p/CRF28 → **432 KB + 164 KB**. Gambar dikompres ke 960px lebar → 76+32 KB.

**Arsitektur pemasangan:** gambar adalah lapisan yang **dijamin tampil** (dipasang duluan di `<img>`), video cuma penyempurna (`<video autoplay muted loop>` dicoba lewat `oncanplay`+`.play()`, kalau gagal/diblokir — umum di in-app browser X — gambar tetap terlihat penuh, tidak ada yang rusak). Kartu teks digeser ke **kanan**, scrim gradien ditambahkan supaya teks terbaca di atas artwork terang. Teks flavor: **menang `THE RIFT STILL BREATHES`**, **kalah `THE RIFT KEEPS WHAT IT TAKES`** (dipilih Claude dari 3 opsi karena Kreko belum menentukan — mudah diganti, cuma satu baris `END_ART` di kode).

Halaman naik ke **1,46 MB** — masih jauh di bawah 5 MB.

> ⚠️ **Verifikasi terakhir tidak lewat browser langsung** — pane browser menolak `file://` di sesi ini. Divalidasi lewat: `node --check` pada blok script, round-trip decode base64→berkas→`ffprobe`+dekode penuh (bukti tidak korup), dan pencocokan visual manual (bukti gambar tidak tertukar menang/kalah). **Uji manual di browser sungguhan tetap perlu** — terutama autoplay video di iOS Safari/in-app browser X.

**Musik — SELESAI (16 Agustus 2026). Kreko memilih `bgm_005`, sudah terpasang.**

Trek: HeyGen `74372fe17b1c467f8d78d32773e13a06` ("Upbeat high-tech electronic synthwave, clean loop, cyber-tech vibe"). Diverifikasi ulang ke katalog — berkas lokal **bit-identik** dengan sumbernya (SHA256 sama) dan katalognya juga 35 dtk, jadi tidak ada versi lebih panjang.

Pembedahannya:

| | |
|---|---|
| Tempo | **110,000 BPM tepat** (NCC gelombang pada periode 8 bar = 17,4546 dtk) |
| Struktur | **16 bar**, dua paruh 8-bar yang mirip (kemiripan spektral 0,893); bar 9–16 sedikit lebih keras |
| Energi | rata sekali — RMS per bar cuma berayun −15,8…−14,6 dB. Tanpa fade masuk/keluar |
| Panjang musikal | **34,908345 dtk** (1.539.458 sampel @44,1k) |
| Sisa berkas | 91 ms ekor reverb — **inilah penyebab loop mentah terdengar tersendat** |

Cara memasangnya (kalau nanti ganti trek, ulangi langkah ini):
1. Potong ke panjang musikal, bukan panjang berkas.
2. **Bungkus ekornya balik ke kepala** (ekor reverb ditumpuk ke awal) supaya gaung bar terakhir tidak terpotong.
3. Sambung dengan **crossfade 6 ms** — diukur, bukan ditebak: 3 ms masih menyisakan lompatan, 15 ms ke atas mulai melumerkan transien downbeat.
4. MP3 96k → base64 → ganti `BGM_B64`, dan setel `BGM_LOOP` ke panjang musikalnya.

Mutu sambungan diukur sebagai jarak log-spektral menyeberangi titik sambung, dibandingkan dengan batas bar biasa **di dalam** trek (patokan "wajar"):

| Cara | Sambungan | Batas bar dalam | Putusan |
|---|---|---|---|
| Loop seluruh berkas 35,000 dtk (cara lama) | **4,042** | rata 2,273 · terburuk 3,384 | lebih menonjol dari batas bar mana pun → terdengar |
| 16 bar + ekor dibungkus + crossfade 6 ms | **0,991** | rata 2,273 | lebih halus dari batas bar biasa |
| Setelah dikompresi MP3 96k | **1,462** | rata 2,370 · **terhalus 1,563** | masih lebih halus dari batas bar paling halus |

Lompatan sampel di sambungan 0,0089 (≈ −41 dBFS) setelah MP3. Loop 8-bar juga diuji (1,183) tapi ditolak: menghilangkan variasi bar 9–16 dan cuma menghemat 210 KB.

**Jebakan gapless MP3.** Encoder MP3 menambah delay di awal dan padding di akhir; kalau decoder mengabaikan tag LAME, `loop=true` akan memutar hening itu tiap siklus. **Terukur di Chromium: padding 0 sampel**, jadi aman. Tetap dipasang pengaman di `bgmPlay()` — kalau `bgmBuf.duration` melebihi `BGM_LOOP`, daerah loop dikunci ke panjang musikal dan awalnya dicari dari sampel nyaring pertama.

**Catatan resampling.** `AudioContext` perangkat berjalan di **48 kHz**, jadi `decodeAudioData` me-resample dari 44,1k. Panjang loop bergeser **−0,5 sampel (−12 µs)** — tidak terdengar, dan pengaman di atas sengaja bertoleransi 2 ms supaya tidak salah menyala karenanya.

Berkas hasil: `docs/Assets/music/bgm_005_loop.mp3` (410 KB) + `bgm_005_loop_x2_preview.mp3` (dua siklus, untuk menguji telinga di detik 34,9). Halaman naik ke **1,65 MB**.

<details><summary>Enam kandidat awal (arsip)</summary>

| Track | Durasi | RMS | Sebaran | Catatan |
|---|---|---|---|---|
| bgm_001 | 23s | −18,1 dB | 8,1 dB | terpasang sekarang |
| bgm_002 | 35s | −18,6 dB | 6,3 dB | terpanjang, energi rata |
| bgm_003 | 23s | −12,1 dB | **1,0 dB** | paling rata — bed paling aman |
| bgm_004 | 26s | −19,4 dB | **52,5 dB** | ada bagian nyaris senyap, akan terdengar putus saat loop |
| bgm_005 | 35s | −15,0 dB | 5,8 dB | panjang + keras |
| bgm_006 | 30s | −12,9 dB | 3,8 dB | keras & rata |

</details>

Diputar lewat `AudioBufferSourceNode` supaya loop tanpa jeda; chiptune sintesis tetap jadi cadangan kalau decode gagal.

**SFX tembakan — katalog HeyGen tidak punya yang 8-bit. Menunggu pilihan Kreko.**

Disisir dengan 10 kueri (`8-bit`, `chiptune`, `arcade`, `laser gun shot`, `pew pew blaster`, `square wave blip`, dll). Katalog `sound_effects` HeyGen ternyata pustaka **sinematik/foley** — isinya whoosh, impact, sub-bass, riser. Skor tertinggi untuk kueri retro cuma 0,70 dan deskripsinya "bloop"/"boing"/"whoosh".

Kandidat terbaik diunduh lalu diukur rasio harmonik ganjil/genap (penanda gelombang kotak = watak 8-bit):

| Kandidat | Panjang | Sapuan | Ganjil/genap | Putusan |
|---|---|---|---|---|
| `af9279e3` | 144 ms | 1300→650 Hz (turun) | 0,95 | bentuk pas, **timbre bukan kotak** |
| `c803096f` | 240 ms | 750→100 Hz (turun) | 0,37 | sinus, lembut |
| `32612507` | 1,58 dtk | 375→583 Hz (naik) | **4,80** | benar-benar kotak, tapi **terlalu panjang** dan naik — itu bunyi power-up, bukan tembakan |

**Temuan yang menentukan:** suara tembakan yang sudah ada di game (`tone(880,620,.055,'square',.05)`) rasio ganjil/genapnya **13,63** — jauh lebih otentik 8-bit daripada apa pun di katalog itu, dan panjangnya 55 ms, pas untuk cooldown 0,14 dtk. Membeli aset dari katalog itu justru menurunkan mutu sekaligus menambah byte.

Dua usulan pengganti sudah dirender untuk dibandingkan (`docs/Assets/sfx/tembakan-perbandingan.mp3`, urutan A sekarang · B chiptune pew · C arcade blip · D kandidat HeyGen), tiap opsi dibunyikan 4× di tempo tembak asli:
- **B "chiptune pew"** — sapuan 1450→420 Hz + oktaf atas + klik pemantik, 75 ms
- **C "arcade blip"** — dua nada bertingkat gaya NES (1180 Hz lalu 760→300 Hz), 80 ms, ganjil/genap 13,54

**Kreko memilih B "chiptune pew" — sudah terpasang** sebagai bunyi Turret (16 Agustus 2026):
`tone(1450,420,.075,'square',.085)` + `tone(2900,840,.045,'square',.030)` + `noise(.018,.045,3200,1200)`.
Shotgun dan Missile **tetap memakai bunyinya sendiri** — tiga senjata harus terdengar berbeda.

Tetap **nol berkas** (disintesis Web Audio), jadi tidak menambah satu byte pun ke bundle. Kandidat HeyGen tidak dipakai sama sekali.

---

## 6 · Jebakan yang sudah terbukti

**iOS tidak bisa dikunci landscape.** Overlay putar HP **sudah dibuat** (16 Agustus 2026), bersama cangkang layar penuh. Kunci orientasi tetap dicoba (`requestFullscreen` + `screen.orientation.lock`) sebagai bonus untuk Android; kegagalannya di iOS ditelan diam-diam karena overlay yang menangani.

Tiga hal yang perlu dijaga di sana:
- **Jalan keluar wajib ada.** Banyak orang menyalakan rotation lock — buat mereka memutar HP tidak mengubah apa pun, dan overlay tanpa jalan keluar jadi pintu buntu. Tombol `Play anyway` muncul setelah 4 detik dan menjalankan game di strip portrait.
- **Keputusan orientasi murni dari `matchMedia`**, tidak pernah dari `innerWidth<innerHeight`. Bilah URL yang muncul-hilang mengubah tinggi viewport dan akan memicu overlay palsu di tengah permainan. Terukur: viewport 812×330 (bilah URL turun) tidak memunculkan overlay.
- **Jaring 400 ms.** Pada harness pengujian, viewport dan `matchMedia` berubah tanpa satu pun event `resize`/`orientationchange`/`change` terkirim — jadi penilaian ulang dititipkan ke interval watchdog yang sudah ada. In-app browser adalah kelas lingkungan yang sama.

**Prototipe tidak punya `<meta name="viewport">`** sampai 16 Agustus 2026. Akibatnya HP merender halaman di lebar 980 px lalu memperkecil seluruhnya — terukur di emulasi: `innerWidth` 980 pada layar 400 px. Sudah ditambahkan dengan `viewport-fit=cover` (wajib supaya `env(safe-area-inset-*)` tidak selalu nol di iPhone).

**Foto profil Discord & pencemaran kanvas — SUDAH DIUJI 16 Agustus 2026, aman.** `cdn.discordapp.com` mengirim `Access-Control-Allow-Origin: *`, jadi dengan `crossOrigin='anonymous'` kanvas tidak tercemar. Diukur dari origin http nyata:

| Kondisi | `toDataURL()` |
|---|---|
| avatar Discord + `crossOrigin='anonymous'` | **ok** (4.282 char) |
| avatar Discord **tanpa** `crossOrigin` | `SecurityError` |
| prototipe utuh, avatar terpasang di HUD, 30 frame | **ok** (145.854 char) |
| host tanpa ACAO + `crossOrigin='anonymous'` | gambar gagal muat → placeholder, kanvas tetap bersih |

Pengamannya ada di `setAvatar()`: `crossOrigin='anonymous'` + `onerror` jatuh ke placeholder. **Jangan dilepas** — tanpa itu satu avatar merusak seluruh ekspor banner.

> ⚠️ **Ranjau di kode yang akan di-port.** `docs/reference/seismic-explained.html:1111` memanggil html2canvas dengan `allowTaint:true`. Di sana aman karena sertifikatnya cuma teks — avatar tidak pernah digambar. Begitu banner memuat avatar, `allowTaint:true` akan membiarkan kanvas tercemar diam-diam lalu `toDataURL()` gagal. **Saat porting: `allowTaint:false`, `useCORS:true`, dan `crossorigin="anonymous"` di tag `<img>` avatar.**
>
> Belum diuji: in-app browser X. Sisa risikonya di sana, bukan di CORS-nya.

**`setPointerCapture` bisa melempar** dan menjatuhkan seluruh handler input. Sudah dibungkus try/catch — jangan dilepas.

**Spasi berhenti menembak — dilaporkan Kreko 16 Agustus, tidak berhasil direproduksi.** Diuji dengan event papan ketik nyata pada empat kondisi fokus (tanpa fokus, tombol *Ulangi*, tombol *Mainkan layar penuh*, kolom URL avatar) — **keempatnya menembak**, jumlah peluru naik tiap kali. Jadi logikanya utuh; tersangkanya lingkungan.

Dua pengerasan tetap dipasang karena keduanya memperbaiki kelas masalah yang nyata:
- **Tombol melepas fokusnya sendiri** sesudah diklik (`blur()`) dan mengembalikannya ke `#stage` yang sekarang punya `tabindex="-1"`. Tanpa ini, tombol yang baru diklik memegang fokus papan ketik dan spasi berikutnya berisiko "menekan tombol itu lagi" — mis. spasi sesudah *Play Again* me-restart ronde alih-alih menembak.
- **Spasi juga di-`preventDefault()` pada `keyup`**, bukan cuma `keydown`. Elemen `<button>` diaktifkan pada keyup, dan perilaku ini berbeda antar browser.

Sisa tersangka yang belum bisa saya uji: **iframe artifact** — event papan ketik hanya sampai ke halaman kalau iframe-nya sedang fokus, dan host bisa menahan spasi untuk gulir. Kalau masih terjadi, yang perlu diketahui: gagalnya di artifact claude.ai atau di berkas lokal, dan sebelum atau sesudah menekan tombol apa pun.

**CLI HeyGen tidak mendukung Windows.** Terpasang di **WSL Ubuntu** di `~/.local/bin/heygen` (v0.7.0, OAuth aktif sampai 25 Agustus, akun jonas.anderg@gmail.com, paket free). Node juga dipasang user-level di `~/.local/bin` di dalam WSL. Jalankan resolve dari dalam WSL dengan `--project /mnt/c/...`.

**Pane browser sering menolak muatan `file://`** di sesi panjang. Kalau kena, validasi lewat `node --check` pada blok script + pemeriksaan tabel sprite, lalu publish artifact dan minta Kreko yang menguji.

---

## 7 · Daftar kerja berikutnya

**Segera** — begitu aset dari Kreko datang:
1. Pasang gambar layar menang & kalah, dengan teks dan tombol digambar di kode
2. ~~Ganti BGM ke track pilihan Kreko~~ — **selesai 16 Agustus 2026**, `bgm_005` terpasang sebagai loop 16 bar. Lihat §5

**Belum ada, sudah direncanakan:**
3. **Intro Guide** — wajib. Harus mengajarkan tiga aturan yang kalau ditemukan lewat kematian akan terasa curang: rift mati seketika · tembakan tak bisa ditahan · kapsul senjata sementara
4. ~~Overlay rotasi landscape~~ — **selesai 16 Agustus 2026** bersama cangkang layar penuh (tombol *Mainkan layar penuh*). **Belum diuji di HP nyata** — itu bagian Kreko
5. ~~Uji CORS avatar Discord~~ — **selesai 16 Agustus 2026, lolos.** Lihat §6
6. Musuh kecil keluar dari rift (sekarang rift cuma bahaya, belum spawner)
7. ~~Boss kapal perang~~ — **selesai 16 Agustus 2026.** Gurita alien mengendarai kapal perang (`boss.gif`, 3 pose dari 36 frame, 104×74 px). Muncul setelah 12 kill **dan** layar bersih dari musuh biasa; sejak itu dialah satu-satunya syarat menang.

   **Tembakan boss dibuat beda kelas, bukan sekadar lebih banyak:** damage **3 segmen** (musuh biasa 1) — empat kali kena = mati dari lambung penuh — peluru r7 dengan inti terang + cincin gelap + ekor bara supaya tak pernah tertukar dengan peluru merah kecil. Tapi lajunya justru **lebih lambat** (118 vs 143 px/dtk) dan didahului **telegraf 0,55 dtk** berupa pendar yang membesar di ujung laras. Itu bukan kelalaian: peluru yang besar dan menyakitkan harus bisa dibaca dulu, prinsip yang sama seperti piringan akresi rift.

   **Terukur:** boss masuk layar 3,86 dtk setelah dipanggil · 3 kali kena peluru boss = 3 penurunan bernilai tepat 3 (tidak ada sumber damage lain di game yang bernilai 3) · boss mati dalam **6,9 dtk** ketukan sempurna memakai Turret dasar (itu batas bawah; sambil menghindar realistisnya 12–20 dtk) · skor akhir 3.650 pada uji menang.

   **Jebakan tata letak yang sudah diperbaiki:** posisi tahan pertama (mepet tepi kanan) membuat badan boss menindih tombol tembak — jempol pemain menutupi hal yang justru harus dilihat. Sekarang tepi kanan sprite di **402**, tombol tembak mulai **403**. Kalau ukuran sprite boss diubah, angka itu harus dihitung ulang.
8. Struktur gelombang bertahap (sekarang spawn datar)
9. Fitur klaim banner — pipeline sudah ada di `docs/reference/seismic-explained.html`, tinggal di-port. Aset banner menyusul dari Kreko
10. Deploy Netlify + uji lintas device

**Keputusan masih terbuka:** stack produksi (Phaser vs lanjut vanilla), leaderboard, dan apakah Shotgun terlalu kuat setelah naik ke 5 pelet.

---

## 8 · Cara kerja yang diharapkan

- **Verifikasi, jangan berasumsi.** Setiap klaim "sudah jalan" harus punya angka atau keluaran nyata di belakangnya. Pakai hook `__*` untuk uji deterministik.
- **Laporkan kegagalan apa adanya.** Kalau ada yang tidak bisa diuji, katakan bagian mana dan kenapa.
- **Jangan diam-diam menambah fitur.** Usulkan, jangan langsung pasang.
- Publikasikan artifact setiap selesai perubahan supaya Kreko bisa langsung menguji.

**Artifact milik proyek ini — catat di sini, jangan andalkan transkrip sesi.**
Sesi bisa dihapus; berkas ini tidak. Untuk memperbarui salah satunya dari sesi
mana pun, kirim URL-nya sebagai parameter `url` saat publish.

| Artifact | URL | Sumber |
|---|---|---|
| SpaceRocky — Pixel Prototype | `https://claude.ai/code/artifact/23a6fa3c-2452-4a9c-a3e0-c86bea65dca5` | `docs/blackhole-mockup.html` |
| Ignition Sequence (dashboard prompt video intro) | `https://claude.ai/code/artifact/62eb3e48-81f4-4e3d-b290-6a5c418c5769` | `docs/intro-dashboard.html` |

Kalau URL-nya hilang juga, keduanya bisa ditemukan lewat daftar artifact milik akun.
- **Kreko kadang menjalankan lebih dari satu sesi Claude Code sekaligus** di working folder yang sama (terbukti 16 Agustus: sesi lain membangun fitur shell layar penuh + kunci rotasi iOS di `docs/blackhole-mockup.html` secara bersamaan). Konsekuensinya:
  - **Publish artifact bisa gagal dengan pesan konflik** ("another session published a newer version"). Itu bukan error — jangan `force:true` secara refleks. WebFetch URL artifact-nya dulu, baca apa yang berubah, gabungkan, baru publish ulang.
  - **Edit ke `blackhole-mockup.html` dengan cara *cari-ganti* string spesifik (regex/replace), bukan menimpa seluruh berkas.** Itu yang menyelamatkan sesi ini — perubahan sesi lain otomatis ikut terbawa karena tidak pernah ditimpa penuh. Menulis ulang seluruh berkas dari memori/draft akan **menghapus pekerjaan sesi lain tanpa disadari**.
  - Sebelum publish, `grep -c` beberapa ID/fungsi kunci di berkas final untuk memastikan tidak ada yang dobel (tanda edit bentrok) dan tidak ada yang hilang (tanda tertimpa).

   **Revisi 16 Agustus setelah Kreko menguji sendiri.** Duelnya terasa terlalu mudah dengan senjata dasar. Penyebabnya bukan nyawa kurang banyak — boss lama **diam di satu tempat** dan mengayun cuma 15 px/dtk, jadi pemain tinggal sejajar lalu menahan tempo tembak. Tiga hal digeser:
   - sprite **104→84 px** (sasaran mengecil, r34→28) — ini yang diminta Kreko
   - ayun vertikal **15→38 px/dtk** — tidak lagi sasaran diam
   - jeda tembak **2,0–3,3 → 1,5–2,6 dtk**

   Hasilnya terukur, memakai Turret dasar dan ketukan sempurna:

   | Skenario | Sebelum | Sesudah |
   |---|---|---|
   | Kapal melacak ketinggian boss sempurna | 6,91 dtk | **10,75 dtk** |
   | Kapal diam di tengah (mendekati main sungguhan) | — | **17,81 dtk** |

   Selisih 10,75 vs 17,81 itu intinya: sekarang ayunan boss **benar-benar berbiaya**. Sebelumnya sway hampir tidak berpengaruh. Kedua skenario tetap bisa menang, jadi bukan jadi mustahil.

   **Peringatan sebelum boss datang** — `THE RIFT SENDS ITS KEEPER`, 2,4 dtk (terukur tepat 2,40), pita merah menyapu masuk + panah di kedua tepi. Teksnya meneruskan lore layar akhir yang memperlakukan rift sebagai sesuatu yang hidup, bukan `BOSS INCOMING` generik.

   > ⚠️ Ini **melanggar aturan terkunci "nol teks di area main"**, atas permintaan Kreko. Kompromi yang saya ambil: digambar dengan font piksel 3×5 yang sama seperti popup skor — pengecualian yang memang sudah disetujui — bukan overlay DOM, supaya tidak ada huruf bergaya lain yang menabrak tampilan piksel.

---

## 9 · Ringkasan sesi ini (16 Agustus 2026) — dari permintaan handoff pertama sampai sekarang

Sesi sebelumnya berhenti tepat setelah §5–§8 di atas ditulis (musik `bgm_005`, boss, SFX chiptune). Sesi ini melanjutkan dari titik itu. Ringkas per topik:

**Senjata — dibetulkan.** `Missile` sebelumnya cuma nama, perilakunya masih blaster biasa dan tidak homing. Dibangun ulang jadi entri `WEAPONS[2]` sungguhan: peluru `homing:1`, tiap frame mencari `foes[]` terdekat dan membelokkan `vx/vy` sampai `HOMING_TURN=3,6 rad/dtk`, sesekali menyemburkan partikel asap lewat `burst()`. Kilatan moncong (`bfx`/`rfx`) ternyata **sudah terpasang** — laporan "belum terpasang" itu masalah ukuran (sekecil 1×1 px), bukan wiring yang hilang; diperbesar 4×. Peluru blaster juga diperbesar (2,5×) — sebelumnya cuma 7×2 px, 0,7% tinggi layar, jadi terasa seperti "tidak pakai aset" padahal aset dan hook `__spr()` sudah membuktikan ke-29 sprite termuat sempurna.

**Musuh kecil — dibalans ulang.** Permintaan Kreko: jangan mati sekali kena. `FOES.s.hp` **1→3** (musuh sedang tetap 5). Tabel di §3 sudah mencerminkan ini.

**Layar menang & kalah — gambar + video terpasang, lihat §5 di atas** (sudah ditulis sesi sebelumnya, masih berlaku, belum ada perubahan lanjutan sesi ini).

**Video intro Grok — dibuatkan spesifikasi lengkap, bukan untuk ditanam ke game.** Permintaan Kreko: dashboard/prompt untuk Grok bikin video intro bergaya pixel seperti game, pakai referensi lukisan Rocky (golem batu raksasa). Dibuat dua berkas baru:
- `docs/04-INTRO-VIDEO.md` — pembacaan brief (pixel-art rendering + desain golem dipertahankan, bukan direduksi jadi blob generik), Style Key (palet 8 warna game persis), blok identitas Rocky, dan **4 shot @±6 detik** (Ancaman → Ignition → Peluncuran → Ke Medan Tempur) karena video Grok sebelumnya (win/lose) selalu mentok ±6 detik per generate — dipecah supaya kalau satu shot meleset, tidak perlu ulang semua.
- `docs/intro-dashboard.html` — dashboard interaktif, tiap shot punya tombol salin prompt (Style+Rocky+Shot digabung otomatis), termasuk gambar referensi kapal tertanam untuk Shot 2. Dipublikasikan sebagai artifact terpisah (bukan bagian dari game).
- `docs/Assets/reference/ship-ref-12x.png` dan `ship-missile-ref-12x.png` — kapal & varian peluncur roket diekstrak dari sprite game, diperbesar 12× (nearest-neighbor), supaya Kreko punya berkas gambar sungguhan untuk dilampirkan ke Grok (bukan cuma deskripsi teks).
- ⚠️ Video intro ini **tidak kena anggaran 5 MB** — dipakai di luar bundle (host terpisah / materi teaser X), bukan pengganti Intro Guide teks/ikon yang masih di daftar kerja (§7 no. 3).

**Dua video Grok yang sudah di-download Kreko — dirapikan ke `docs/Assets/intro/`.** Sebelumnya duduk lepas di root folder (`video ancaman.mp4`, `video peluncuran.mp4`):
- `shot1-ancaman.mp4` (752×416, 6,04 dtk) — dipindah apa adanya.
- `shot3-peluncuran-full.mp4` (752×416, 6,04 dtk) — disimpan sebagai arsip mentah. Isinya ternyata **dua bagian**: key-art golem diam (0–~2,9 dtk) lalu baru shot peluncuran kapal sungguhan (~3,0–6,04 dtk, berakhir kilatan putih).
- `shot3-peluncuran-cropped.mp4` (3,04 dtk, 848 KB) — **berkas siap pakai**, dipotong tepat di detik 3,0 sesuai permintaan Kreko (`ffmpeg -ss 3.0 ... -crf 18`), diverifikasi lewat decode penuh + inspeksi frame pertama: dibuka langsung di kapal yang meluncur dengan mata Rocky menyala di kokpit — persis "bagian rocky meluncur" yang diminta.
- Root folder sudah bersih dari video lepas; yang tersisa di root cuma dua rekaman referensi game asli (Win/Lose Brawl Stars).

**Insiden sesi paralel — terjadi 2×, ditangani sesuai §8.**
1. Konflik publish artifact intro-dashboard ("another session published a newer version") — diselesaikan dengan WebFetch versi live, bandingkan penanda fitur, `grep -c` untuk pastikan tidak ada yang dobel/hilang, baru publish ulang dengan `force:true` sebagai merge yang beralasan, bukan timpa buta.
2. `git status` menunjukkan perubahan besar yang bukan buatan sesi ini: boss musuh, pemilihan `bgm_005`, kandidat SFX baru. **Tidak dikomit** sampai Kreko eksplisit minta ("lakukan commit") — sesuai aturan kerja §8. Setelah izin didapat, semua perubahan itu ikut dikomit di commit sesi ini (lihat pesan commit) karena sudah terverifikasi cocok dengan yang didokumentasikan di §3–§5.

**Diuji di HP sungguhan — dikonfirmasi Kreko aman.** ("sudah saya tes di HP, gamenya sudah aman.") Ini konfirmasi manual pertama di perangkat nyata sepanjang proyek; sebelumnya semua verifikasi lewat `node --check`, hook `__*`, dan inspeksi visual berkas karena pane browser menolak `file://` sepanjang sesi.

**Belum dikerjakan / masih terbuka:**
- Teks flavor layar kalah (`THE RIFT KEEPS WHAT IT TAKES`) masih pilihan Claude, belum dikonfirmasi Kreko — lihat §5.
- Intro Guide teks/ikon (§7 no. 3) masih belum dikerjakan — video intro Grok ini pelengkap, bukan pengganti.

**`Game Over Banner/` — aset baru dari Kreko, BELUM ditinjau siapa pun (26 Agustus 2026).** Muncul di root sebagai folder tak terlacak: `banner game over.gif`, `banner game  over polos.gif` (varian polos, perhatikan spasi ganda pada namanya), dan `font.png`. Total 1,7 MB. **Tidak dirujuk kode maupun dokumen mana pun.**

Kemungkinan besar ini aset untuk fitur klaim banner di §7 no. 9 yang selama ini tercatat "menyusul dari Kreko" — versi polos + font terpisah persis pola yang dibutuhkan untuk menaruh nama/skor dinamis di atasnya. **Belum dikonfirmasi ke Kreko.** Jangan diintegrasikan sebelum jelas peruntukannya.

**`boss.rar`/`middle.rar`/`small.rar` — sudah ditinjau (16 Agustus 2026), isinya dicek lewat parsing header RAR + CRC32** (tidak perlu unrar/7z yang memang tidak ada di mesin ini — hanya nama berkas & checksum dari header archive, bukan ekstraksi isi):

| Arsip | Isi | Status |
|---|---|---|
| `boss.rar` | `boss.gif` (315.180 B) + `boss no bg.gif` (varian, 1,54 MB) | `boss.gif` **CRC32 identik** dengan `docs/Assets/enemies/boss.gif` yang sudah terpasang. Arsip mentah dari aset yang sudah jadi — tidak ada tindakan diperlukan. |
| `small.rar` | `small white bg.gif` (137.384 B) + `small no bg.gif` (varian, 357 KB) | `small white bg.gif` **CRC32 identik** dengan `docs/Assets/enemies/small.gif` yang sudah terpasang. Sama — arsip mentah, tidak ada tindakan diperlukan. |
| `middle.rar` | `rev mid no bg.gif` (609 KB) + `rev mid white bg.gif` (96,8 KB) | **Awalan "rev" = revisi.** CRC32 **tidak cocok** dengan `medium.gif` yang sekarang dipakai — ini sprite musuh sedang **yang berbeda**, kemungkinan desain baru yang belum pernah diintegrasikan. Ditanyakan ke Kreko (16 Agustus): jawaban "tidak ada preferensi" — **belum diputuskan, belum diswap**. Perlu tool ekstraksi RAR (belum ada di mesin ini, sama seperti kendala `Seismic Game.rar` di §4) sebelum bisa dilihat/diintegrasikan. Tetap dibiarkan sebagai arsip tak terpakai sampai ada keputusan.

---

## 10b · Tahap 0 premortem — SELESAI (26 Agustus 2026)

Lima perbaikan dari `docs/05-PREMORTEM.md` §D. Semuanya terverifikasi lewat hook `__*`; kegagalan yang muncul di sweep terakhir ternyata artefak alat uji (kanvas 0×0 karena pane browser tersembunyi meruntuhkan seluruh koordinat sentuh ke satu titik), bukan bug — WASD dan spasi terbukti jalan lewat jalur yang tidak bergantung rect kanvas.

| # | Perbaikan | Bukti |
|---|---|---|
| 0.1 | **Batas waktu 100 dtk** + timer terlihat | Ronde selalu berakhir; hitung mundur ditaruh paling awal di `update()` sebelum cabang apa pun |
| 0.2 | **Tiga ikon kontrol di kartu judul** | `DRAG TO FLY` · `TAP TO SHOOT` · `RIFTS KILL INSTANTLY`; lapisannya `pointer-events:none` supaya sentuhan tetap tembus |
| 0.3 | **Tenggang rift 15 dtk** | 1,66 dtk vs 1,28 dtk (+30% waktu bertahan dari tepi sumur) |
| 0.4 | **Skor skala 1 → 3**, memutih & membesar sesaat saat naik | Pip musuh/bar boss digeser y15→26 supaya tidak ditabrak |
| 0.5 | **Kartu hasil di SEMUA akhir ronde** | Kotak skor + tombol simpan tidak lagi eksklusif kemenangan; `cardKey` memilih aset & teks tweet per hasil |

**Kartu bagikan varian kalah memakai banner POLOS.** Versi berteks dicoba lebih dulu dan tulisan `Game Over` bawaannya menabrak kolom skor. Dua tambalan gagal berturut-turut — menggeser gambar memotong tulisannya di tepi, panel scrim membuatnya memudar di tengah kata. Yang benar adalah yang memang disiapkan Kreko: varian tanpa tulisan, karena kartu menggambar wordmark dan skornya sendiri.

**Anggaran:** halaman 1,91 → **2,00 MB** (+96 KB base64 untuk banner polos 720 px).

---

## 10 · Build produksi & deploy (16 Agustus 2026)

`docs/blackhole-mockup.html` adalah halaman **dokumentasi**, bukan halaman produksi: ada prosa Indonesia, panel diagnosa, kolom uji avatar, dan 20 hook `window.__*` yang bisa dipakai curang (`__heal`, `__summonBoss`, `__equip`, `__place`). Itu semua tidak boleh tayang.

**`build-dist.py`** (di root) mengubahnya jadi `dist/`. Sengaja transformasi otomatis, bukan salinan tangan — begitu prototipenya berubah, jalankan ulang dan hasilnya ikut, tidak pernah melenceng.

```bash
python build-dist.py
```

Menghasilkan:

| Berkas | Isi |
|---|---|
| `dist/index.html` | 1,70 MB — game saja, layar penuh, tanpa hook |
| `dist/og.jpg` | 75 KB — key art menang, untuk pratinjau kartu X |
| `dist/_headers` | header keamanan + cache Netlify |

Yang dilakukan skripnya: membuang blok hook diagnosa · mengganti judul jadi `SpaceRocky` + meta Open Graph/Twitter · menyembunyikan seluruh prosa dokumentasi lewat CSS (**disembunyikan, bukan dihapus** — skrip game memegang referensi ke sebagian id-nya, menghapusnya berarti menulis ulang penanganan input menjelang rilis) · memaksa cangkang layar penuh sejak muat · menelan Esc supaya cangkang tidak bisa dimatikan.

**Terverifikasi pada build produksi:** judul benar · kelas `shell` aktif · kanvas 1280×720 rasio 1,778 muat penuh · **nol** prosa terender, tinggi halaman = tinggi viewport (tidak ada gulir) · hook hilang (`__state`/`__heal` undefined) · nol error konsol · overlay rotasi tetap jalan di portrait 400×820 termasuk jalan keluarnya · game bisa dimulai dan menembak.

> ⚠️ **`SITE_URL` di `build-dist.py` masih placeholder** (`https://spacerocky.netlify.app`). Kartu pratinjau X memakai URL absolut — kalau domainnya beda, gambar pratinjaunya tidak muncul. Ganti satu baris itu lalu build ulang.

### Kartu skor untuk dibagikan

Layar menang punya tombol **Save Image** yang merender kanvas **1600×900** (rasio in-feed X): key art menang + wordmark `SPACEROCKY` + angka skor besar + `THE RIFT STILL BREATHES` + kredit. Semua teks memakai font piksel game, jadi nol berkas font dan konsisten dengan tampilan game. Latar memakai data URI, jadi kanvas tidak tercemar dan `toBlob()` aman.

Tiga jalur keluar, berurutan dari yang terbaik:
1. **Web Share API dengan berkas** — langsung ke aplikasi X di HP. Dipakai kalau `navigator.canShare({files})` mengizinkan.
2. **Tombol Download** — `<a download>`.
3. **Tekan-lama gambarnya** — gambar selalu ditampilkan penuh di overlay, jadi jalur ini selalu ada.

> ⚠️ Di **artifact claude.ai**, unduhan diblokir sandbox — tombol Download tidak berfungsi di sana. Di Netlify berfungsi normal. Untuk menguji jalur simpan, pakai build `dist/`, bukan artifact.


---

## 10c · Layar kalah dibangun ulang di sekitar banner (commit `94aa26c`)

**Sebelumnya banner Kreko cuma jadi latar** di balik wash gelap 86% + scrim diagonal + kartu teks kanan. Kreko mengetesnya di HP dan memintanya dibalik: bannernya yang jadi halaman.

Yang berubah di `docs/blackhole-mockup.html`:

| Hal | Sebelum | Sesudah |
|---|---|---|
| Gelapnya | wash penuh + scrim diagonal | dua pita vertikal di tepi atas-bawah saja; pita tengah bening |
| Judul | `Ship Lost` (DOM) disembunyikan, tulisan menyatu di gambar | wordmark `GO_WORD` dari `Game Over Banner/font.png` |
| Baris lore | `THE RIFT KEEPS WHAT IT TAKES` | dihapus dari jalur kalah |
| Rincian ronde | `Hull breached. 3 hostiles left…` | disembunyikan (`oSub.hidden`) |
| Tata letak | kartu kanan, rata kanan | kolom penuh, rata tengah, `space-between` |
| Teks tweet | `The rift kept me.` | `Game over at N points in SpaceRocky. Beat that.` |

**Aset.** `END_IMG_LOSE` dan `END_VID_LOSE` diganti varian **polos** (tanpa tulisan) dari `banner game  over polos.gif` — 960×542, palet 48 warna, video boomerang 46 frame @12fps CRF 26. Karena `END_IMG_LOSE` sendiri kini polos, `END_IMG_LOSE_PLAIN` (salinan kedua yang dulu khusus kartu bagikan) **dibuang**. Halaman 2,00 → **1,92 MB**.

`GO_WORD` dipotong dari `font.png` di **kisi aslinya 248×41** (nearest, bukan LANCZOS). Diperkecil halus, garis putih 1 px di sekeliling huruf hilang jadi pink rata; nearest mempertahankannya, dan ukurannya cuma 2.304 char base64 vs 9.960 kalau LANCZOS.

**Kunci CSS yang mudah dilanggar lagi:**
- `.endTop` menyusut ke lebar anaknya kalau tidak diberi `width:100%` — ia item flex yang di-center, jadi persen apa pun di dalamnya mengukur dirinya sendiri, bukan panggung. Wordmark sempat 109 px, bukan 420 px, karena ini.
- Latar `.over` ada **di bawah** gambar full-bleed, jadi mengubahnya tidak mencerahkan apa pun — hanya melemahkan cadangan saat gambar gagal dimuat. Yang mengatur gelapnya adalah `.overScrim`.
- `.gap{margin-top:auto}` yang mendorong blok "kamu" ke dasar papan — bukan kebetulan tata letak.

**Terverifikasi:** panggung 760×428 dan 760×352 (landscape HP pendek), wordmark 420 px, tidak ada tumpang tindih skor/tombol, video polos autoplay, Play Again mereset, Save Image tetap membangun kartu (kini tanpa tabrakan tulisan karena bannernya memang polos), layar **menang tidak berubah**, `dist/` punya `oWord` dan nol hook.

## 10d · Usulan papan skor (mockup, belum dibangun)

Artifact: **https://claude.ai/code/artifact/8f5c1652-632c-49bc-beea-7303422bc1eb**

Tiga layar memakai token warna/tipografi game persis: (1) papan setelah ronde, Today/All Time, barismu selalu tampil walau peringkat 812 · (2) `CLAIM YOUR PLACE` — identitas **handle X**, bukan tiga huruf arcade, karena papan berisi @handle adalah distribusinya sendiri · (3) All Time saat pemain masih jauh.

**Rekomendasi: jangan tayang di hari peluncuran.** Papan kosong di jam pertama lebih merugikan daripada tidak ada papan. Kalau tetap mau, kirim **Today saja** — papan harian mulai kosong secara wajar tiap hari.

Konsekuensi teknis yang belum ada di proyek ini: backend (Netlify Functions + satu tabel), **kredensial pertama** (kunci DB — wajib di Netlify Environment, tidak pernah di repo), skor dihitung di klien jadi **bisa dicurangi** (peredam realistis: batas atas, rate limit, simpan durasi ronde), dan handle pemain jadi konten publik yang perlu moderasi. Ukuran bundel tidak terpengaruh (~4 KB, nol aset).
