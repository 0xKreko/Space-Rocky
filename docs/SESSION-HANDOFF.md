# SpaceRocky — Serah Terima Sesi

**Tempel seluruh berkas ini sebagai pesan pertama di sesi baru.**
Terakhir diperbarui: 16 Agustus 2026

---

## Cara pakai

Kamu adalah game developer saya. Saya **Kreko (@0xKreko)**, pembangun komunitas untuk **Seismic** — blockchain L1 fokus privasi. Saya menulis dalam bahasa Indonesia dan mengharapkan balasan bahasa Indonesia. Saya ingin penilaian profesional yang jujur, termasuk penolakan berargumen kalau ide saya lemah — bukan kepatuhan buta.

Working folder: `C:\Users\jonas\Downloads\Project Seismic SpaceRocky`

**Baca dulu tiga berkas ini sebelum menjawab apa pun:**
1. `HANDOFF.md` — konteks proyek lengkap, keputusan terkunci beserta alasannya
2. `docs/01-REVERSE-ENGINEERING.md` — pembedahan game referensi
3. `docs/blackhole-mockup.html` — prototipe yang bisa dimainkan (satu berkas, 552 KB)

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

**Hook diagnosa** `window.__*` di dekat bagian bawah skrip: `__state __step __equip __aim __heal __place __spr __shots __mus __weapState __begin`. Semua angka "terukur" di dokumen berasal dari sini. **Buang saat build produksi.**

---

## 4 · Aset

```
docs/Assets/
├─ background/   2 nebula + 2 video (satu nebula sudah tertanam)
├─ enemies/      small.gif · medium.gif
└─ music/        bgm_001..006.mp3 (preview untuk dipilih)
Seismic Game.rar (root) — kapal, meteor, blaster, roket
```

**Sudah dipasang:** kapal 3 frame + varian peluncur roket · meteor 3 kelas × 3 frame · blaster · roket · kilatan moncong · dua musuh × 3 frame · latar nebula.

**Masih digambar kode:** rift, kapsul power-up, ledakan, seluruh HUD, joystick, tombol tembak, font angka.

**Catatan pemrosesan aset** — semua aset digambar dalam kanvas bersama 1024×622, jadi posisinya bermakna. Skala global `G = 40/725`. GIF musuh tidak punya transparansi — latarnya dihapus dengan **flood fill dari tepi**, bukan color key (kalau color key, mata putih karakter ikut berlubang). GIF 36 frame sebenarnya cuma **3 pose**; sisanya pengulangan.

---

## 5 · Yang baru diputuskan, belum selesai

**Layar menang & kalah.** Spesifikasi lengkap + 4 prompt di `docs/03-END-SCREENS.md`. Sudah diputuskan: **landscape 1920×1080**, teks menang **`THE RIFT STILL BREATHES`**, Rocky digambarkan sebagai golem batu raksasa mengikuti karya Kreko sendiri. Rocky di sepertiga kiri frame, sisi kanan lapang untuk teks. Teks tidak dibakar ke gambar — digambar di kode. **Menunggu gambar dari Kreko.**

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

**iOS tidak bisa dikunci landscape.** Overlay putar HP belum dibuat. Kerjakan lebih awal.

**Foto profil Discord bisa mencemari kanvas banner** → `toDataURL()` melempar `SecurityError` dan tombol unduh rusak total. Prototipe punya kolom uji URL avatar di bawah canvas. **Uji ini minggu pertama, bukan minggu terakhir.**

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
4. Overlay rotasi landscape (jebakan iOS)
5. Uji CORS avatar Discord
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
