# SpaceRocky — Reverse Engineering Referensi & Analisis Hambatan

**Tanggal:** 7 Agustus 2026
**Disusun oleh:** Claude (game dev)
**Untuk:** Kreko (@0xKreko) — Project Seismic SpaceRocky
**Metode:** Ekstraksi + analisis frame dari dua video referensi di working folder (ffmpeg). Total 135 frame contact-sheet @0.5fps + 60 frame padat @1–4fps + 13 still resolusi penuh + crop 4× pada HUD/senjata.

> ⚠️ **Catatan jujur soal cakupan analisis:** saya menganalisis **video (visual)**, bukan audio. Track audio ada (AAC 48kHz stereo 192kbps) tapi saya tidak bisa mendengarkannya — semua pernyataan soal sound design di dokumen ini adalah *rekomendasi*, bukan hasil observasi.

---

## 1. Identifikasi Referensi

Video referensi **bukan** gameplay Brawl Stars biasa. Itu adalah **"PROJECT LASER"** — minigame arcade tersembunyi yang muncul di layar *Maintenance Break* Brawl Stars, dimainkan oleh karakter **8-Bit** (mesin arcade berkaki). Bukti dari frame:

- Boot screen palsu ala DOS/BSOD: `C:\8-BIT>Hello 8-Bit. Welcome to 8-Bit.`
- Title card `PROJECT LASER` (logo emas + pink neon)
- Header Brawl Stars asli tetap terlihat di seluruh rekaman ("Maintenance break · Estimated time 47m")

**Implikasi penting:** ini bukan game standalone dengan dokumentasi publik. Semua spesifikasi di bawah adalah hasil observasi frame, bukan data resmi. Dan seluruh aset di dalamnya adalah **IP milik Supercell** (lihat §6-D).

---

## 2. Struktur Sesi (Game Flow)

Diukur dari kedua video:

| Tahap | Video WIN (159s) | Video LOSE (112s) | Catatan |
|---|---|---|---|
| Boot screen DOS palsu | 0–10s | — (dipotong) | Teks bergulir, prompt `[Y]` |
| Title card PROJECT LASER | ~10–14s | — | Logo dengan komet emas |
| Cutscene ruang arcade | 14–28s | 0–24s | 8-Bit + kamera dolly, subtitle bawah |
| Dialog box | 24–33s | 20–26s | "WELCOME TO THE FIRST SPACE COMBAT GAME PILOTED BY THE ARCADE CABINET ON WHICH IT IS PLAYED." → "PLAYER ONE GET READY." → "NAVIGATE THE COSMOS. BLAST YOUR ENEMIES." |
| **Gameplay aktif** | **34–148s (≈114 dtk)** | **28–98s (≈70 dtk)** | Kontrol muncul fade-in |
| Outro dialog | 148–150s | 98–104s | WIN: "THAT WAS EASY." / LOSE: "NOOOOOOOOOOOOO HAPPY... ONLY SAD." |
| End screen | 150–159s | 104–112s | WIN: `MISSION: ACCOMPLISHED?` / LOSE: neon `GAME OVER` |

**Temuan kunci:** ini adalah pengalaman **arcade run ~70–115 detik**. Bukan game panjang. Skala ini realistis untuk kita — dan itu kabar baik.

**End screen WIN** (teks lengkap, terbaca jelas di frame 152s):
> VICTORY DOES NOT LEAD TO LIBERATION. A SUPERMASSIVE BLACK HOLE STILL LIVES DEEP WITHIN THE CORE OF YOUR CABINET. WILL YOU EVER FIND IT?
> `[EXIT GAME]` `[TRY AGAIN]`

**End screen LOSE:** 8-Bit tersungkur di kabinet arcade, neon `GAME OVER` pink, speech bubble "EVIL WINS AGAIN", tombol `[EXIT GAME]` `[TRY AGAIN]`.

---

## 3. Spesifikasi Teknis Terukur

### 3.1 Layar & Kamera
| Item | Nilai observasi |
|---|---|
| Resolusi rekaman | 1918×852 (WIN, 30fps) · 1280×576 (LOSE, ~24fps) |
| Aspect ratio game | **≈2.25 : 1** — ultrawide landscape (HP layar penuh, landscape terkunci) |
| Orientasi | **Landscape only** |
| Kamera | Follow-cam horizontal + vertikal, smoothing/lerp jelas terlihat; pemain tidak dikunci di tengah — ada dead-zone, kapal bisa bergerak bebas ~30% area layar sebelum kamera ikut |
| Dunia | Open-space bebas (bukan auto-scroller). Tidak ada batas dinding yang terlihat |

### 3.2 Latar (Parallax)
Terlihat minimal **3 lapis**:
1. Gradien ungu vertikal (`#3A1470`-ish di tengah → `#1A0838`-ish di tepi) — statis
2. Bintang kecil titik + garis streak putih — bergerak lambat
3. Planet dekoratif (gas giant abu-abu, planet cincin, batu coklat) — bergerak lebih cepat, **tidak bisa ditembak, tidak memberi damage** (kapal lewat menembusnya di beberapa frame)

### 3.3 HUD
| Elemen | Posisi | Detail terukur |
|---|---|---|
| Portrait + Health bar | Kiri atas | Ikon kepala karakter + bar **12 segmen** persegi hijau-mint dengan outline putih, background hitam. Segmen berkurang satu per satu (bukan bar mulus) |
| Joystick | Kiri bawah | Ring putih ⌀ ~170px + 4 segitiga arah (atas/bawah/kiri/kanan) di tepi ring, knob bulat abu-biru ⌀ ~65px. **Floating**: posisi ring bergeser mengikuti titik sentuh awal |
| Tombol tembak | Kanan bawah | Ring putih ⌀ ~190px, tombol crimson ⌀ ~150px, di dalamnya sticker kuning bertulis `FIRE!` + emoticon `↓` (gimmick lucu, sticker sengaja miring/kertas) + manik kecil abu di tepi ring |
| Skor / timer / wave counter | — | **Tidak ada.** Zero. |

> **Ini penting:** tidak ada skor, tidak ada leaderboard, tidak ada progress bar. Referensi murni "selesaikan lalu lihat punchline". Untuk kampanye X kita, ini adalah **kekosongan produk** — lihat §6-G.

### 3.4 Kontrol
- Twin-stick **semu**: joystick kiri = gerak 8 arah (analog). Tombol kanan = tembak.
- **Arah tembak = arah hadap kapal**, dan arah hadap mengikuti arah gerak horizontal (kapal flip sprite saat bergerak ke kiri). Tidak ada aim independen.
- Tembakan tampak **auto-repeat saat ditahan** (rate ±5 peluru/detik pada senjata dasar).

---

## 4. Entitas (Inventaris Lengkap)

### 4.1 Pemain
Kapal mirip **van/ice-cream truck luar angkasa** berwarna putih-lavender:
- 2–3 nozzle thruster biru menyala di belakang (animasi loop nyala)
- Kaca depan dengan pilot terlihat
- Turret kecil 3-laras di atap (ini yang berganti saat power-up)
- Skid pendaratan di bawah
- Sprite **flip horizontal** saat berbalik arah

### 4.2 Senjata (3 tipe — sesuai brief bos)
Dari observasi, senjata **berganti visual turret di atap** dan **berdurasi terbatas** (±12–15 detik, lalu kembali ke default).

| # | Nama kerja | Visual turret | Proyektil | Observasi |
|---|---|---|---|---|
| 1 | **Default / Triple Turret** | 3 laras kecil abu-biru | Titik cyan kecil, satu per satu | Rate ±5/dtk, damage rendah, jangkauan penuh layar |
| 2 | **Shark Cannon** | Modul berbentuk **kepala hiu** biru gelap dengan mata | Torpedo cyan besar bercahaya, berkelompok 3–5, menyebar sedikit | Damage jelas lebih tinggi — musuh medium mati 1–2 hit |
| 3 | **Burst / Radial** (paling sulit dikonfirmasi) | — | Ledakan titik-titik oranye melingkar di sekitar target | Terlihat di 3 momen (119s, 124s, 152s). Bisa jadi ini *efek ledakan musuh*, bukan senjata ketiga |

> ⚠️ **Ketidakpastian jujur:** saya bisa mengonfirmasi **2 senjata** dengan yakin (default + shark cannon). Senjata ke-3 tidak pernah terlihat jelas di kedua video — kemungkinan run yang direkam tidak pernah mendapatkannya. Rekomendasi: **kita rancang senjata ke-3 sendiri** (§5), tidak perlu menebak-nebak.

### 4.3 Power-up (Bintang)
- Sprite: **bintang 8-sisi kuning-oranye dengan wajah** (ikon Star Power Brawl Stars), animasi berdenyut
- **Sumber: drop dari musuh medium yang mati** — bukan spawn acak. Di beberapa frame terlihat bintang persis di posisi musuh yang baru meledak
- Pickup = kontak kapal, ada flash putih sesaat, lalu turret berganti

### 4.4 Asteroid / Meteor (sumber damage)
Dua hal berbeda yang sering tertukar:
- **Planet dekoratif** (abu/coklat, diam) → **tidak berbahaya**, hanya latar
- **Meteor** (batu coklat + ekor api oranye, bergerak cepat diagonal/horizontal) → **ini yang memberi damage**. Kepadatannya naik drastis di fase akhir (di detik 60–70 video LOSE terlihat 8+ meteor sekaligus di layar)

### 4.5 Musuh — 3 tipe (persis seperti brief bos)

| Tipe | Sprite | Perilaku observasi | Spawn |
|---|---|---|---|
| **Kecil — Drone** | Robot mungil putih-abu dengan lampu merah, ukuran ±1/6 pemain | Melayang pelan, tidak menembak (tidak terlihat proyektil dari mereka), damage kontak. Mati 1 hit | **Keluar dari rift/blackhole** — terkonfirmasi: di frame 55s terlihat 4 drone mengelilingi satu rift |
| **Medium — Roket berpilot** | Roket merah-marun dengan kubah kaca + pilot, sirip, nyala mesin oranye | Mengejar pemain horizontal, **menembak proyektil merah kecil**. Butuh beberapa hit. **Drop bintang saat mati** | Muncul dari tepi layar |
| **Besar — Battleship** | Kapal perang merah besar (±3× pemain) dengan **pilot alien hijau di kubah atas**, 2 mesin oranye besar, turret bawah | Bergerak lambat, menembak: (a) roket kecil beruntun, (b) **semburan/kerucut merah besar** — terlihat jelas sebagai penyebab kematian di video LOSE. Butuh banyak hit | Fase akhir. **Bisa lebih dari satu sekaligus** (di video LOSE terlihat 2 battleship bersamaan) |

### 4.6 Blackhole / Rift — ⚠️ TEMUAN PENTING
**Sprite:** oval vertikal ungu bergerigi dengan celah putih menyala di tengah, memancarkan partikel cahaya. Ukuran ±1/3 pemain.

**Perilaku di referensi: SPAWNER, BUKAN INSTANT-DEATH.**

Saya memeriksa ini secara khusus. Di kedua video, pemain **melewati dan nyaris menyentuh rift berkali-kali tanpa efek apa pun** (health bar tetap penuh). Contoh paling jelas: video LOSE detik ~61, kapal dan rift hampir bertumpuk, tidak terjadi apa-apa. Kematian di video LOSE murni karena **HP habis** akibat semburan battleship + meteor.

> **Ini artinya mekanik "blackhole = tersedot & otomatis kalah" adalah TAMBAHAN dari bos, bukan salinan referensi.** Itu tidak masalah — tapi ada konsekuensi desain yang perlu bos tahu. Lihat §6-H.

---

## 5. Kurva Kesulitan (Waves) — Hasil Rekonstruksi

Dari urutan kemunculan entitas di video WIN (t = detik sejak kontrol aktif):

| Fase | Waktu | Isi |
|---|---|---|
| 1 — Warm-up | 0–15s | Hanya meteor jarang + planet dekoratif. Ruang kosong, pemain belajar kontrol |
| 2 — Rift | 15–35s | Blackhole rift muncul + drone kecil. Meteor bertambah |
| 3 — Dogfight | 35–65s | Musuh medium (roket) masuk, mulai ada tembakan balik. Bintang mulai drop |
| 4 — Escalation | 65s+ | Battleship besar masuk, semua tipe simultan, meteor sangat padat |
| 5 — Clear | — | Setelah battleship terakhir mati → cutscene menang |

**Kondisi menang:** habiskan musuh di fase akhir (tidak ada indikator "boss health bar" — pemain tidak diberi tahu kapan akan selesai).
**Kondisi kalah:** HP 12 segmen habis → ledakan + flash putih → Game Over.

---

## 6. Analisis Hambatan — Objektif

Diurutkan dari yang paling berisiko menggagalkan target "kualitas sama".

### A. 🔴 KRITIS — Aset Rocky tidak ada sama sekali
Saya sudah menyisir seluruh working folder. **Tidak ada satu pun file bernama/berisi Rocky.** Yang ada di `Web for Seismic/assets/` dan `_archive/brandkit/`:
- `mark.svg`, `seismic-logo-transparent.png` — logo Seismic
- `stone-render.png` — batu enkripsi faceted plum (render 3D)
- `wordmark-light.svg`, 27× `Logo Black-*.svg` — variasi logo
- Foto NYC, sertifikat ornate, PFP Kreko

Tidak ada karakter, tidak ada sprite sheet, tidak ada turnaround, tidak ada style guide karakter.

**Konsekuensi:** ini bukan pekerjaan "adaptasi", ini pekerjaan **penciptaan karakter dari nol** plus produksi sprite. Estimasi kebutuhan minimum:

| Aset | Frame minimum | Catatan |
|---|---|---|
| Rocky idle + thruster loop | 4–6 | + versi flip |
| Rocky hit-flash + death explosion | 8–12 | |
| 3 varian turret/senjata | 3–6 | terpasang di Rocky |
| Proyektil ×3 tipe | 6–9 | |
| Drone kecil (idle + death) | 6 | |
| Musuh medium (idle, tembak, death) | 10–14 | |
| Boss (idle, 2 serangan, death) | 16–24 | |
| Rift blackhole loop | 8–12 | animasi distorsi |
| Meteor tumble loop | 6–8 | |
| Bintang power-up berdenyut | 4–6 | |
| Ledakan generik (2 ukuran) | 16–20 | |
| Planet/latar parallax | 10–15 still | |
| **Total kasar** | **≈100–140 frame** | belum termasuk UI, cutscene, end-screen art |

**Risiko terbesar bukan jumlahnya — tapi konsistensi.** Generator AI gambar tidak bisa menghasilkan sprite sheet yang koheren antar-frame. Kalau kita andalkan AI mentah, hasilnya akan "goyang" dan langsung terbaca murah dibanding referensi Supercell. Ini penyebab nomor satu game komunitas terlihat amatir.

**Mitigasi yang saya rekomendasikan:**
1. Rocky sebagai **bentuk sederhana & geometris** (batu faceted Seismic itu sendiri — sudah ada di `stone-render.png`). Bentuk geometris jauh lebih mudah dianimasikan secara konsisten dan **sudah on-brand**.
2. Animasi lewat **kode, bukan frame**: rotasi, squash/stretch, scale, tint, partikel. Satu sprite statis + transformasi terprogram bisa terlihat sangat hidup. Ini memangkas kebutuhan frame 60–70%.
3. Efek (ledakan, thruster, rift) pakai **particle system + shader**, bukan sprite sheet.

### B. 🔴 KRITIS — Orientasi landscape di iOS
Referensi berjalan landscape penuh di HP. Di web:
- **Android Chrome:** bisa dikunci landscape via Fullscreen API + `screen.orientation.lock()`
- **iOS Safari:** **tidak bisa sama sekali.** Tidak ada orientation lock, dan Fullscreen API untuk elemen non-video tidak tersedia.

Kalau link disebar lewat X, mayoritas pembuka adalah **in-app browser X di HP**, yang bahkan lebih terbatas lagi.

**Mitigasi (pilih satu, harus diputuskan sebelum coding):**
1. Overlay "putar HP kamu" + game landscape (paling mirip referensi, tapi ada friksi)
2. Desain **portrait-first** dengan area main vertikal (menyimpang dari referensi, tapi zero friksi — dan portrait justru lebih natural untuk shooter)
3. Responsif dua-duanya (paling mahal)

### C. 🟠 TINGGI — "Kualitas sama" itu 80% *game feel*, bukan mekanik
Mekaniknya sendiri sederhana (saya bisa bangun logikanya dalam hitungan hari). Yang membuat referensi terasa mahal adalah lapisan *juice*:
screen shake berlapis · hit-flash putih 2 frame · knockback · particle trail di setiap proyektil · parallax 3 lapis · easing joystick · squash-stretch saat manuver · chromatic aberration saat kena · freeze-frame 3 frame saat boss mati · layering audio.

Ini murah untuk dikoding tapi **mahal untuk di-tuning**. Butuh iterasi berulang dengan mata yang rewel. Jangan diperlakukan sebagai "polish di akhir" — ini harus dianggarkan sebagai fase tersendiri (~25–30% total waktu).

### D. 🟠 TINGGI — Risiko IP
- **Mekanik game tidak dilindungi hak cipta** → menyalin cara mainnya: aman.
- Yang **tidak aman**: sprite, karakter 8-Bit, layout HUD persis, sticker "FIRE!", teks boot DOS, frasa "MISSION: ACCOMPLISHED?", neon "GAME OVER", musik.
- Semua itu harus di-**reskin total**, bukan ditiru garis-per-garis. Termasuk teks dialog — tulis ulang dengan suara Seismic.
- Kedua, **brand Seismic sendiri**: kalau ini akan diumumkan sebagai peluncuran di komunitas dan di-quote di X, pastikan penggunaan Rocky + logo sudah sesuai aturan brand Seismic. Ini perlu dikonfirmasi bos ke pihak Seismic sebelum launch, bukan setelah.

### E. 🟡 SEDANG — Audio
Referensi punya chiptune loop + ±15 SFX. Sering dilupakan lalu jadi bottleneck di minggu terakhir. Perlu diputuskan sejak awal: lisensi royalty-free vs generate vs komisi. Plus: **iOS mewajibkan user gesture untuk unlock AudioContext** — harus ditangani di tombol "START".

### F. 🟡 SEDANG — Performa & ukuran bundle
Orang membuka link dari X, di HP, pakai data seluler. Kalau loading >5 detik, mereka pergi.
- **Target hard budget: total bundle < 5 MB.**
- Ini menutup opsi **Godot web export** (WASM 20–40MB, first-load lambat di HP) dan Unity WebGL (lebih parah lagi).
- Texture atlas wajib, bukan opsional. Semua PNG lewat kompresi.

### G. 🟡 SEDANG — Kekosongan produk: tidak ada alasan main dua kali
Referensi adalah lelucon 90 detik dengan punchline. Sekali tamat, selesai. Untuk kampanye X yang tujuannya **di-quote komunitas**, kita butuh sesuatu yang membuat orang mau posting:
- Skor + waktu penyelesaian (referensi tidak punya)
- Atau: rank/tier saat menang (bisa pakai pola Magnitude yang sudah ada di `seismic-explained.html`)
- Atau: leaderboard

Saya sarankan **minimal skor + waktu**, karena itu yang membuat screenshot layak di-share. Ini penambahan kecil di kode tapi dampak kampanyenya besar.

### H. 🟡 SEDANG — Blackhole instant-death akan terasa tidak adil
Ini catatan desain, bukan penolakan — keputusan tetap di bos.

Di referensi, rift adalah spawner yang bisa dilewati. Kalau kita ubah jadi **sentuh = langsung kalah**, sementara layar juga penuh meteor, proyektil, dan boss yang mendorong pemain bergerak reaktif — pemain akan sering mati karena mundur ke belakang tanpa melihat. Itu terbaca sebagai bug, bukan tantangan.

**Kalau bos tetap mau instant-death (dan saya siap bangun begitu), saya sarankan 3 pengaman ini:**
1. **Telegraphing**: rift punya *event horizon* — cincin luar yang terlihat jelas, radius ±2× hitbox mematikan
2. **Gravitasi bertahap**: masuk zona luar = kapal ditarik pelan + layar bergetar + audio meninggi → pemain punya ~0.8 detik untuk melawan dengan joystick. Baru kalau gagal, tersedot.
3. **Rift tidak spawn di dekat pemain**, dan tidak bergerak.

Dengan tiga itu, tersedot ke blackhole berubah dari "hukuman acak" jadi **momen paling dramatis di game** — dan animasi tersedotnya jadi hook visual yang sangat layak di-share.

### I. 🟡 SEDANG — Fitur Claim Banner tidak bisa diverifikasi di Netlify statis
Bos akan kirim aset banner nanti. Arsitekturnya perlu diputuskan **sekarang** karena mempengaruhi struktur kode.

Masalah: kalau claim murni client-side, **siapa pun bisa memalsukannya** — buka DevTools, panggil fungsi claim, dapat banner tanpa main. Untuk kampanye yang hadiahnya "bukti kamu menamatkan game", ini melemahkan nilainya.

| Opsi | Cara | Biaya | Anti-cheat |
|---|---|---|---|
| **A. Honor system** | Menang → tombol claim → render banner client-side | Gratis, ~1 hari | Nol |
| **B. Signed token** (rekomendasi) | Netlify Function tanda-tangani hasil run (HMAC), banner hanya render kalau signature valid | Gratis di free tier, ~2–3 hari | Menahan 90% orang awam |
| **C. Full backend + DB** | Validasi replay, leaderboard persisten | Ada biaya + maintenance | Kuat |

**Rekomendasi: B.** Netlify Functions gratis di free tier, dan **kita sudah punya semua pola pendukungnya di project `Web for Seismic`**:
- Discord OAuth implicit flow (`CLIENT_ID 1514362882589200395`, guild Seismic) — sudah jalan di `seismic-explained.html`
- Pipeline sertifikat: html2canvas → Download / Copy to clipboard / **Share on X** dengan hashtag + tag `@SeismicSys` + kredit `@0xKreko`

Banner claim pada dasarnya adalah **sertifikat versi kedua**. Kita reuse, bukan bangun ulang. Itu penghematan besar.

**Yang saya butuhkan dari bos saat banner final siap:**
1. File banner resolusi penuh (PNG/SVG) + versi tanpa teks
2. Area/koordinat field dinamis (nama, skor, tanggal, tier)
3. Ukuran target X (1600×900 untuk in-feed landscape)
4. Teks tweet default + hashtag

---

## 7. Rekomendasi Stack

**Phaser 3 + TypeScript + Vite → static build → Netlify.**

Alasan:
- Arcade physics, sprite/atlas pipeline, input touch, WebAudio — semua built-in. Tidak perlu bangun engine.
- Output = static files → Netlify langsung, tanpa konfigurasi
- Bundle Phaser ±1.2MB gzipped → muat dalam budget 5MB
- Ekosistem matang, dokumentasi bagus, banyak contoh shooter

Yang saya pertimbangkan lalu tolak:
- **Godot 4 web export** — ditolak: WASM 20–40MB, first-load buruk di HP (§6-F)
- **Unity WebGL** — ditolak: lebih berat lagi
- **Canvas 2D murni** — kontrol maksimal tapi kita harus tulis sendiri input, audio, atlas, scene manager. Menambah 2–3 minggu tanpa keuntungan nyata
- **PixiJS** — renderer bagus tapi bukan game engine; tetap harus bangun sistem sendiri
- **Kaplay/Kaboom** — cepat untuk prototip, kurang matang untuk shipping

**Struktur repo yang saya usulkan:**
```
Project Seismic SpaceRocky/
├─ spacerocky/           ← game (repo GitHub baru)
│  ├─ src/scenes/        Boot · Preload · Menu · Game · GameOver · Claim
│  ├─ src/entities/      Player · Enemy · Boss · Drone · Meteor · Rift · Powerup
│  ├─ src/systems/       Spawner · Waves · Juice · Audio · Input
│  ├─ public/assets/     atlas · audio · banner
│  ├─ netlify/functions/ sign-run.ts   (opsi B claim)
│  └─ vite.config.ts
├─ docs/                 ← dokumen ini + ref-frames
└─ Web for Seismic/      ← project lama (repo terpisah, jangan dicampur)
```

> ⚠️ **Catatan repo:** `Web for Seismic/_archive/remotion/node_modules/` berisi ribuan file. Kalau folder root ini di-`git init` lalu di-push apa adanya, repo pertama bos akan langsung berat dan berantakan. **Jangan satukan.** Buat repo baru khusus `spacerocky/` dengan `.gitignore` bersih.

---

## 8. Estimasi Realistis

Dua tingkat kualitas, jujur:

| Target | Deskripsi | Estimasi |
|---|---|---|
| **"Kualitas sama persis"** | Aset pixel-art tangan setara studio, 100+ frame animasi konsisten, audio original, cutscene beranimasi | **Tidak realistis tanpa pixel artist berdedikasi.** Bagian kode ~2–3 minggu; bagian aset 6–10 minggu untuk satu artist. Ini bottleneck-nya, dan tidak bisa dipercepat dengan AI tanpa kehilangan konsistensi |
| **"Kualitas layak launch komunitas"** | Rocky geometris on-brand, animasi lewat kode + partikel, juice penuh, audio berlisensi, cutscene still-image + teks | **≈3–4 minggu** kalau aset ditangani paralel dengan kode. Ini yang saya rekomendasikan |

Pembagian kasar untuk target realistis:
- Minggu 1 — core loop: gerak, tembak, kamera, meteor, HP, mati/menang
- Minggu 2 — 3 musuh + rift + 3 senjata + waves
- Minggu 3 — juice, audio, UI, cutscene, tuning balance
- Minggu 4 — claim banner, Netlify, tes lintas device (iOS/Android/in-app browser X), bugfix

---

## 9. Log Keputusan

Diputuskan bos pada 7 Agustus 2026. Ini yang mengikat implementasi.

| # | Topik | Keputusan | Konsekuensi |
|---|---|---|---|
| 1 | **Orientasi** | **Landscape + overlay "putar HP"** | Paling mirip referensi (2.25:1). Harus ada layar overlay rotasi; di iOS tidak bisa dipaksa, hanya diminta. Uji lintas device wajib masuk timeline (§6-B) |
| 2 | **Blackhole** | **Instant-death + 3 pengaman**, tapi **cincin peringatan dihapus di game** dan tidak ada opsi nyala/mati | Piringan akresi harus **selebar radius bahaya** — rift jadi objek besar, bukan sprite kecil. Lihat catatan di bawah |
| 3 | **Rift bergerak** | **Rift bergerak sendiri** dari kanan ke kiri | Pengaman #3 (jarak aman spawn) jadi otomatis: rift selalu masuk dari luar layar, tidak bisa muncul mendadak di badan pemain. Aturan spawn terpisah tidak diperlukan lagi |
| 4 | **Kapal pemain** | **Spaceship dengan Rocky sebagai pilot**, bukan Rocky sebagai kapalnya | Rocky terlihat di kokpit. Daftar sprite berubah total dari rencana awal |
| 5 | **Arah hadap** | **Selalu menghadap kanan**, tanpa flip/rotasi | Tembakan selalu ke depan → menembak musuh di depan jadi mudah. Menghapus semua pose arah-kiri dari daftar aset — penghematan nyata |
| 6 | **Asteroid** | **Gem Seismic** | On-brand, dan gem faceted mudah dianimasikan konsisten |
| 7 | **Produksi aset** | **Kapal digambar tangan oleh bos; sisanya AI** | Kapal buatan tangan jadi *style key* yang dilampirkan ke setiap prompt AI — arah penyesuaian jadi benar (§`02-ASSET-HANDOFF-PROMPTS.md`) |
| 8 | **Claim banner** | **Honor system, dibangun agar bisa naik ke signed token** | Discord OAuth tetap wajib (foto profil + validasi keanggotaan Seismic). Verifikasi kemenangan ditunda, tapi seluruh proses claim ditaruh di balik satu pintu fungsi supaya bisa dipindah ke server tanpa bongkar ulang |

### Catatan konsekuensi keputusan #2 — penting

Menghapus cincin peringatan memindahkan seluruh beban *telegraphing* ke **desain sprite rift itu sendiri**. Artinya rift tidak boleh lagi jadi sprite kecil dengan tarikan luas tak terlihat — **yang terlihat harus sama dengan yang membunuh.**

Sudah diuji di prototipe (`docs/blackhole-mockup.html`): dengan piringan akresi selebar sumur gravitasi dan rift bergerak mendekat sendiri, pemain yang **diam total** tetap mendapat **1,40 detik** antara mulai tertarik dan mati. Tanpa satu pun elemen UI. Angka itu yang jadi patokan; kalau di game jadi jauh lebih pendek, ada yang salah dengan ukuran sprite rift-nya.

### Yang masih terbuka

- Skor / waktu penyelesaian sebagai bahan screenshot untuk kampanye X (§6-G) — belum diputuskan, tapi tidak memblokir apa pun
- Konfirmasi izin penggunaan Rocky + logo Seismic untuk peluncuran resmi (§6-D)
- Uji dini: pengambilan foto profil Discord ke kanvas banner bisa terhalang aturan keamanan browser — harus dites minggu pertama, bukan minggu terakhir

---

## 10. Lampiran — Frame Referensi

Tersimpan di `docs/ref-frames/`:

| File | Isi |
|---|---|
| `01-gameplay-hud-weapon-shark.jpg` | Gameplay penuh: HUD, joystick, tombol FIRE, shark cannon aktif, musuh medium |
| `02-blackhole-star-meteor.jpg` | Rift blackhole close-up, bintang power-up, meteor api, planet dekoratif |
| `03-boss-battleship.jpg` | Boss battleship + pilot alien hijau, drone kecil, dua rift |
| `04-small-drones-from-rift.jpg` | Bukti drone kecil spawn dari rift (4 drone mengelilingi 1 rift) |
| `05-win-screen.jpg` | End screen MISSION: ACCOMPLISHED? + teks lengkap |
| `06-weapon-shark-cannon.jpg` | Crop 4×: turret shark + torpedo cyan |
| `07-weapon-default-turret.jpg` | Crop 4×: turret default 3-laras |
| `08-hud-healthbar.jpg` | Crop 4×: health bar 12 segmen |
| `09-fire-button.jpg` | Crop 4×: tombol FIRE dengan sticker kuning |
| `10-lose-gameover.jpg` | Urutan kematian → neon GAME OVER |
