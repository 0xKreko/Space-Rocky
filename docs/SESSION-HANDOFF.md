# SpaceRocky — Serah Terima Sesi

**Tempel seluruh berkas ini sebagai pesan pertama di sesi baru.**
Terakhir diperbarui: 16 Agustus 2026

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
| Kapal | 40×21 px · thrust 500 · drag 3,0 · angin kiri 40 · miring ±17° |
| Nyawa | 12 segmen · kebal 0,9 dtk setelah kena |
| Rift | inti 13 · titik tanpa balik 36 · tepi sumur 78 · hanyut 21 px/dtk · maks 3 |
| Batu | kecil r5/2hit/45% · sedang r8/4hit/35% · besar r13/7hit/20% |
| Musuh kecil | 3 nyawa, cepat, **tidak menembak**, 120 poin |
| Musuh sedang | 5 nyawa, lambat, menembak, 250 poin |
| Menang | 12 kill · bonus lambung 50/segmen |
| Drop kapsul | 18% + jarak min 3 kill + jaminan 6 kill → **2,75 kapsul/ronde** terukur |

### Tiga senjata

| # | Nama | Peluru | Kapal | Kilatan | Amunisi |
|---|---|---|---|---|---|
| 0 | Turret | blaster cepat | normal | `bfx` | tak terbatas |
| 1 | Shotgun | 5 pelet menyebar | normal | `bfx` | 14 |
| 2 | Missile | **roket pengejar** (3,6 rad/dtk) | dengan peluncur | `rfx` | 10 |

Moncong dibaca dari kanvas bersama aset: blaster di **+16,5, +5,6** (laras bawah), roket di **+19,7, −7,8** (peluncur atas).

### Arsitektur

Satu berkas HTML, nol dependensi. Buka langsung di browser. Sprite ditanam sebagai data URI base64. Audio disintesis Web Audio + satu MP3 katalog. Loop rAF dengan watchdog: kalau halaman terlihat tapi tak ada frame >400 ms, loop dinyalakan ulang.

**Hook diagnosa** `window.__*` di dekat bagian bawah skrip: `__state __step __equip __aim __heal __place __spr __shots __mus __weapState __begin __shell __enterShell __exitShell __evalOrient`. Semua angka "terukur" di dokumen berasal dari sini. **Buang saat build produksi.**

**Cangkang layar penuh.** Tombol *Mainkan layar penuh* mengangkat `.stage` jadi lapisan tetap yang mengisi viewport; halaman dokumentasi tetap utuh di belakangnya, dan Esc atau tombol ✕ mengembalikannya. Ukuran kanvas dihitung penuh di CSS — `width:min(100dvw − safe-area, (100dvh − safe-area) × 16/9)` — jadi tidak ada perhitungan tata letak di JS. Jangan diganti `max-height:100%`: di dalam grid dengan baris auto, persentase itu tidak mengikat dan kanvas jadi lebih tinggi dari layar (terukur: 457 px di viewport 400 px).

---

## 4 · Aset

```
docs/Assets/
├─ background/   2 nebula + 2 video (satu nebula sudah tertanam)
├─ enemies/      small.gif · medium.gif
├─ endscreens/   win-source.jpg/.mp4 · lose-source.jpg/.mp4 (mentah, aset final ada di HTML)
└─ music/        bgm_001..006.mp3 (preview untuk dipilih)
Seismic Game.rar (root) — kapal, meteor, blaster, roket
```

**Sudah dipasang:** kapal 3 frame + varian peluncur roket · meteor 3 kelas × 3 frame · blaster · roket · kilatan moncong · dua musuh × 3 frame · latar nebula · **key art menang & kalah + video boomerang loop** (§5).

**Masih digambar kode:** rift, kapsul power-up, ledakan, seluruh HUD, joystick, tombol tembak, font angka.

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

**Musik.** Enam kandidat sudah di-resolve dari katalog HeyGen ke `docs/Assets/music/`. `bgm_001` yang terpasang sekarang. **Menunggu Kreko memilih.**

| Track | Durasi | RMS | Sebaran | Catatan |
|---|---|---|---|---|
| bgm_001 | 23s | −18,1 dB | 8,1 dB | terpasang sekarang |
| bgm_002 | 35s | −18,6 dB | 6,3 dB | terpanjang, energi rata |
| bgm_003 | 23s | −12,1 dB | **1,0 dB** | paling rata — bed paling aman |
| bgm_004 | 26s | −19,4 dB | **52,5 dB** | ada bagian nyaris senyap, akan terdengar putus saat loop |
| bgm_005 | 35s | −15,0 dB | 5,8 dB | panjang + keras |
| bgm_006 | 30s | −12,9 dB | 3,8 dB | keras & rata |

Cara memasang track pilihan: crossfade 0,5 dtk (ekor dilebur ke kepala) → MP3 96k → base64 → ganti `BGM_B64`. Diputar lewat `AudioBufferSourceNode` supaya loop tanpa jeda; chiptune sintesis tetap jadi cadangan kalau decode gagal.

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

**CLI HeyGen tidak mendukung Windows.** Terpasang di **WSL Ubuntu** di `~/.local/bin/heygen` (v0.7.0, OAuth aktif sampai 25 Agustus, akun jonas.anderg@gmail.com, paket free). Node juga dipasang user-level di `~/.local/bin` di dalam WSL. Jalankan resolve dari dalam WSL dengan `--project /mnt/c/...`.

**Pane browser sering menolak muatan `file://`** di sesi panjang. Kalau kena, validasi lewat `node --check` pada blok script + pemeriksaan tabel sprite, lalu publish artifact dan minta Kreko yang menguji.

---

## 7 · Daftar kerja berikutnya

**Segera** — begitu aset dari Kreko datang:
1. Pasang gambar layar menang & kalah, dengan teks dan tombol digambar di kode
2. Ganti BGM ke track pilihan Kreko

**Belum ada, sudah direncanakan:**
3. **Intro Guide** — wajib. Harus mengajarkan tiga aturan yang kalau ditemukan lewat kematian akan terasa curang: rift mati seketika · tembakan tak bisa ditahan · kapsul senjata sementara
4. ~~Overlay rotasi landscape~~ — **selesai 16 Agustus 2026** bersama cangkang layar penuh (tombol *Mainkan layar penuh*). **Belum diuji di HP nyata** — itu bagian Kreko
5. ~~Uji CORS avatar Discord~~ — **selesai 16 Agustus 2026, lolos.** Lihat §6
6. Musuh kecil keluar dari rift (sekarang rift cuma bahaya, belum spawner)
7. Boss kapal perang
8. Struktur gelombang bertahap (sekarang spawn datar)
9. Fitur klaim banner — pipeline sudah ada di `docs/reference/seismic-explained.html`, tinggal di-port. Aset banner menyusul dari Kreko
10. Deploy Netlify + uji lintas device

**Keputusan masih terbuka:** stack produksi (Phaser vs lanjut vanilla), leaderboard, dan apakah Shotgun terlalu kuat setelah naik ke 5 pelet.

---

## 8 · Cara kerja yang diharapkan

- **Verifikasi, jangan berasumsi.** Setiap klaim "sudah jalan" harus punya angka atau keluaran nyata di belakangnya. Pakai hook `__*` untuk uji deterministik.
- **Laporkan kegagalan apa adanya.** Kalau ada yang tidak bisa diuji, katakan bagian mana dan kenapa.
- **Jangan diam-diam menambah fitur.** Usulkan, jangan langsung pasang.
- Publikasikan artifact setiap selesai perubahan supaya Kreko bisa langsung menguji: URL tetap `https://claude.ai/code/artifact/23a6fa3c-2452-4a9c-a3e0-c86bea65dca5` selama republish dari path berkas yang sama.
- **Kreko kadang menjalankan lebih dari satu sesi Claude Code sekaligus** di working folder yang sama (terbukti 16 Agustus: sesi lain membangun fitur shell layar penuh + kunci rotasi iOS di `docs/blackhole-mockup.html` secara bersamaan). Konsekuensinya:
  - **Publish artifact bisa gagal dengan pesan konflik** ("another session published a newer version"). Itu bukan error — jangan `force:true` secara refleks. WebFetch URL artifact-nya dulu, baca apa yang berubah, gabungkan, baru publish ulang.
  - **Edit ke `blackhole-mockup.html` dengan cara *cari-ganti* string spesifik (regex/replace), bukan menimpa seluruh berkas.** Itu yang menyelamatkan sesi ini — perubahan sesi lain otomatis ikut terbawa karena tidak pernah ditimpa penuh. Menulis ulang seluruh berkas dari memori/draft akan **menghapus pekerjaan sesi lain tanpa disadari**.
  - Sebelum publish, `grep -c` beberapa ID/fungsi kunci di berkas final untuk memastikan tidak ada yang dobel (tanda edit bentrok) dan tidak ada yang hilang (tanda tertimpa).
