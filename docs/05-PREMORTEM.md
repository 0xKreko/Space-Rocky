# SpaceRocky — Premortem

**Kreko (@0xKreko) · 16 Agustus 2026**

Metode premortem: **anggap kampanye sudah gagal**, lalu mundur mencari sebabnya. Bukan daftar risiko generik — setiap butir di bawah berasal dari pemeriksaan berkas nyata di working folder, dan yang bisa diuji sudah saya uji sendiri. Angka yang saya tulis adalah hasil ukur, bukan perkiraan; kalau sesuatu tidak bisa saya uji, saya bilang tidak bisa.

**Cara membacanya:** §1 adalah skenario kegagalannya. §2–§5 sebabnya, diurut dari yang paling mematikan. §6 daftar hal yang justru sudah kuat — supaya tidak ada yang dirombak padahal tidak perlu. §7 urutan kerja yang saya sarankan.

---

## 1 · Skenario kegagalan

> Tautan diposting di X. Sekitar 3.000 orang mengklik. Sebagian besar menutup tab sebelum game muncul. Yang masuk, main sekali, kalah, lalu keluar tanpa memposting apa pun. Tidak ada satu pun banner Discord yang diklaim — karena fiturnya memang belum ada. Tidak ada yang tahu berapa persen yang benar-benar main, karena tidak ada satu baris analitik pun. Kampanye selesai dalam 48 jam tanpa jejak.

Tiga kalimat itu masing-masing punya penyebab teknis yang konkret dan bisa diperbaiki sekarang.

---

## 2 · Penyebab mematikan — kampanye bisa gagal walau gamenya sempurna

### 2.1 Fitur klaim banner belum ada sama sekali

Tujuan produk di `SESSION-HANDOFF.md` §1 berbunyi: *klik dari X → main → menang → **klaim banner berfoto profil Discord** → bagikan ke X*. Mata rantai keempat itulah alasan kampanye ini dibuat.

Yang ada sekarang di kode cuma **kartu skor** (`buildCard()`, 1600×900). Kartu itu bagus — sudah saya render dan periksa, kanvasnya tidak tercemar, blob-nya jadi. Tapi ia **bukan** banner berfoto profil Discord. Pipeline claim-nya masih duduk sebagai rujukan di `docs/reference/seismic-explained.html`, belum di-port.

Konsekuensinya: alasan orang mau menang hilang. Kartu skor bisa dibuat siapa saja tanpa main. Banner ber-PFP tidak.

> **Ini risiko nomor satu.** Semua butir lain di dokumen ini bisa dibiarkan dan kampanye masih jalan. Yang ini tidak.

### 2.2 Layar kalah adalah jalan buntu — dan kalah itu hasil yang paling sering

Saya paksa game ke kondisi kalah lalu baca DOM-nya:

```
mode: "lose"
tombol yang tampil: ["Play Again"]
tombol Simpan Gambar: tersembunyi
kotak skor: tersembunyi
```

Pemain yang kalah tidak diberi **apa pun** untuk dibagikan — bahkan skornya sendiri disembunyikan. Padahal untuk pemain baru yang datang buta dari X, kalah adalah hasil yang paling mungkin pada percobaan pertama.

Ini membuang mayoritas trafik kampanye. Kartu "aku kalah, skorku sekian, coba kalahkan" justru sering lebih viral daripada kartu menang, karena mengundang balasan.

### 2.3 Nol analitik

Saya sisir seluruh berkas produksi: tidak ada Plausible, tidak ada GA, tidak ada `fetch` ke endpoint mana pun, tidak ada `beacon`. Nol.

Artinya setelah kampanye berjalan, pertanyaan-pertanyaan ini **tidak bisa dijawab sama sekali**: berapa yang membuka tautan, berapa yang benar-benar mulai main, berapa yang menyelesaikan ronde, berapa yang menang, berapa yang menekan Bagikan. Tanpa itu, kampanye berikutnya menebak lagi dari nol.

Empat `fetch` sederhana pada `ready → play`, `win`, `lose`, dan `share` sudah cukup, dan tidak menambah berat yang berarti.

### 2.4 Kartu pratinjau X menunjuk domain yang mungkin salah

`build-dist.py` baris 24:

```python
SITE_URL = 'https://spacerocky.netlify.app'   # --- ganti ini setelah domain Netlify-nya pasti ---
```

Nilai ini masuk ke `og:image`, `og:url`, dan `twitter:image`. Kalau domain aslinya nanti berbeda (Netlify sering memberi sufiks acak kalau nama sudah dipakai), maka **kartu pratinjau di X rusak** — tautan tampil tanpa gambar.

Di X, tautan tanpa gambar kehilangan sebagian besar daya kliknya. Ini satu baris yang, kalau lupa diganti, memotong kampanye di titik paling awal.

Tambahan: `og.jpg` yang dihasilkan berukuran **960×540** dan isinya **key art layar menang**. Dua catatan — X menganjurkan lebar ≥1200 px untuk `summary_large_image`, dan memakai artwork kemenangan sebagai thumbnail berarti **membocorkan ending** sebelum orang main.

---

## 3 · Penyebab distribusi — game bagus yang tidak sampai ke pemain

### 3.1 `dist/` di-gitignore dan tidak ada konfigurasi Netlify

Terverifikasi:

```
$ git check-ignore -v dist/index.html
.gitignore:15:dist/	dist/index.html
```

Tidak ada `netlify.toml`, tidak ada `_redirects`, dan tidak ada build command yang tersimpan di repo. Jadi kalau Netlify disambungkan ke GitHub, **yang ter-deploy adalah repo tanpa `dist/`** — hasilnya situs kosong.

Sekarang ini hanya bisa di-deploy dengan menyeret folder `dist/` secara manual. Itu bekerja, tapi rapuh: tidak ada yang mencegah `dist/` basi terhadap `docs/blackhole-mockup.html`, dan tidak ada jejak versi mana yang sedang tayang.

**Perbaikan:** tambahkan `netlify.toml` dengan `publish = "dist"` dan `command = "python build-dist.py"`, lalu keluarkan `dist/` dari `.gitignore` — atau tetap abaikan tapi pastikan build jalan di CI.

### 3.2 Aturan cache di `_headers` tidak mengenai URL yang sebenarnya dibuka orang

Isi `dist/_headers` yang dihasilkan:

```
/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
/index.html
  Cache-Control: public, max-age=0, must-revalidate
```

Netlify mencocokkan **path permintaan**. Orang yang datang dari X membuka `https://situs/` — bukan `https://situs/index.html`. Jadi blok `Cache-Control` itu **tidak pernah kena** untuk pengunjung sungguhan.

Akibatnya berkas 1,24 MB itu memakai kebijakan cache bawaan. Saat kamu memperbaiki bug lalu deploy ulang, sebagian pemain masih menerima versi lama dari cache — dan kamu tidak akan tahu, karena tidak ada analitik (§2.3).

**Perbaikan:** ubah `/index.html` menjadi `/` — atau lebih aman, gabung ke blok `/*`.

### 3.3 Satu berkas 1,24 MB tanpa indikator memuat

Terukur:

| | |
|---|---|
| `dist/index.html` mentah | **1.777.187 byte** (1,78 MB) |
| setelah gzip -9 | **1.241.592 byte** (1,24 MB) |
| setelah brotli -q11 | 1.219.085 byte (1,19 MB) |

Kompresi hampir tidak menolong karena isinya base64 dari data yang **sudah** terkompresi (JPEG, MP4, MP3, PNG). Anggaran <5 MB memang aman — tapi anggaran bukan satu-satunya yang penting.

Masalahnya bentuknya: **satu berkas tunggal, dan tidak ada yang bisa dimainkan sebelum byte terakhir tiba.** Di 4G lemah dalam in-app browser X, itu beberapa detik layar hitam tanpa penjelasan apa pun — tanpa spinner, tanpa progress, tanpa logo. Orang yang datang dari scroll X tidak menunggu layar hitam.

Yang membuatnya lebih tajam: base64 video layar akhir (menang + kalah) ikut diunduh **di awal**, padahal baru dipakai di detik ke-90 — dan hanya salah satu dari keduanya yang akan terpakai.

**Perbaikan bertingkat, dari yang paling murah:**
1. Sisipkan layar-muat piksel sederhana yang langsung tampil (beberapa ratus byte, di atas `<script>`). Ini saja sudah menghilangkan layar hitam.
2. Pindahkan dua video layar akhir keluar dari bundel, muat malas saat ronde berjalan. Menghemat ±600 KB dari muatan awal dan tidak mengubah tampilan sedikit pun — arsitekturnya sudah memperlakukan video sebagai penyempurna opsional (`finish()`), jadi ini perubahan berisiko rendah.

### 3.4 Tidak ada Content-Security-Policy

`_headers` memasang `nosniff` dan `Referrer-Policy` — bagus. Tapi belum ada CSP. Untuk halaman yang menarik gambar lintas-domain (avatar Discord) dan membuka `twitter.com`, CSP yang ketat itu murah dan sepadan.

---

## 4 · Bug yang sudah saya reproduksi

### 4.1 Keyboard tidak bisa memulai ulang setelah ronde pertama — **terkonfirmasi**

Penyebabnya `docs/blackhole-mockup.html` baris 1136:

```js
window.addEventListener('keydown',function(){ ac(); if(mode==='ready'){ mode='play'; musStart(); } },{once:true});
```

`{once:true}` berarti listener ini menyala **sekali seumur halaman**. Setelah ronde pertama, `reset()` mengembalikan `mode='ready'`, tapi listener-nya sudah tidak ada lagi.

Hasil uji saya, berurutan pada satu halaman:

| Langkah | `mode` sesudahnya |
|---|---|
| muat halaman | `ready` |
| tekan Spasi | **`play`** ✅ |
| klik *Play Again* | `ready` |
| tekan Spasi, W, lalu Enter | **`ready`** ❌ tetap beku |

Sebagai pembanding, jalur sentuh saya uji terpisah dan **selalu** berhasil (`ready → play`), jadi ini murni masalah keyboard.

Dampaknya: pemain desktop yang menekan *Play Again* melihat layar `PRESS ANYWHERE TO WAKE THE RIFT` yang tidak merespons tombol apa pun. Game terlihat rusak. Mereka harus mengklik kanvas — dan tidak ada yang memberi tahu itu.

Ini menyakitkan justru pada **putaran main-ulang**, yaitu hal yang paling dibutuhkan game pengejar skor.

**Perbaikan:** buang `{once:true}` dan jaga agar tidak memulai dua kali:

```js
window.addEventListener('keydown',function(){
  ac();
  if(mode==='ready'){ mode='play'; musStart(); }
});
```

### 4.2 Berkas sumber tidak punya `<meta charset>` — mojibake terlihat di teks game

`docs/blackhole-mockup.html` tidak punya deklarasi charset sama sekali (terverifikasi: tidak ada `charset` dalam 400 byte pertama; berkasnya sendiri UTF-8 yang sah, 215 byte non-ASCII).

Ini bukan teori. Saat saya sajikan lewat HTTP lalu paksa kalah, teks yang benar-benar dilihat pemain berbunyi:

```
Pulled into the rift. 0.00s of warning Â· score 0.
```

Tanda `Â·` itu seharusnya `·`. Judul tab juga terbaca `SpaceRocky â€” Pixel Prototype`.

`build-dist.py` **sudah** menambahkan charset, jadi build produksi aman — dan Netlify juga mengirim charset di header. Tapi berkas sumber inilah yang kamu buka sehari-hari untuk menguji, dan inilah yang dikirim ke orang lain sebagai prototipe.

**Perbaikan:** tambahkan `<meta charset="utf-8">` sebagai baris pertama berkas sumber. Satu baris, nol risiko.

### 4.3 Sisa kecil di build produksi

Dua hal yang lolos dari `build-dist.py`, keduanya tidak berbahaya tapi tidak sesuai maksud skripnya:

- **`window.__cardReady` masih ada** di `dist/index.html`. Skripnya membuang blok hook diagnosa, tapi baris ini ditulis di dalam `openShare()`, di luar blok itu. Tidak bisa dipakai curang — cuma penanda boolean.
- **Komentar JS bahasa Indonesia ikut tayang.** Nama "Kreko" muncul **6 kali** di `dist/index.html`, berikut catatan desain seperti *"Kreko menguji duel ini dan menyebutnya terlalu mudah"* dan *"Ikon segitiga dihapus atas permintaan Kreko"*. Skripnya membuang prosa dari **DOM**, tapi tidak menyentuh komentar di dalam `<script>`.

Siapa pun yang membuka View Source membaca seluruh catatan pengembangan internal. Bukan lubang keamanan, tapi untuk rilis publik atas nama Seismic ini terbaca ceroboh — dan komentar itu juga ikut menambah byte pada §3.3.

**Perbaikan:** tambahkan satu tahap pembuang komentar di `build-dist.py` (hati-hati: jangan sampai merusak string base64 — buang hanya baris yang seluruhnya komentar `//`).

---

## 5 · Risiko desain permainan

### 5.1 Intro Guide belum ada, padahal pemain datang buta

`SESSION-HANDOFF.md` §7 no. 3 menandainya **wajib**, dan §2 mengunci prinsipnya:

> *Sebuah aturan hanya terasa tidak adil kalau ditemukan dengan cara mati*

Tiga aturan ini sekarang **hanya bisa ditemukan dengan cara mati**:
1. Rift = mati seketika (tanpa cincin peringatan; jendelanya ±1,4 detik)
2. Tembakan tidak bisa ditahan — harus diketuk
3. Senjata kapsul bersifat sementara, dibatasi amunisi

Untuk pemain yang datang dari X tanpa konteks apa pun, ini menyalahi prinsip yang kamu tetapkan sendiri. Digabung dengan §2.2 (kalah = jalan buntu), percobaan pertama yang berakhir kalah tanpa penjelasan adalah titik keluar paling besar di seluruh funnel.

Font piksel sudah punya A–Z lengkap dan `drawText()` sudah menerima parameter skala — jadi Intro Guide bisa dibuat **tanpa satu berkas pun tambahan**. Bahannya sudah siap, tinggal dirakit.

### 5.2 Teks flavor layar kalah belum kamu setujui

`THE RIFT KEEPS WHAT IT TAKES` masih pilihan saya, bukan pilihanmu — sudah dicatat di §5 handoff dan masih menunggu keputusan. Satu baris di `END_ART`.

### 5.3 Skor tidak bisa diverifikasi

Kabar baiknya: di build produksi, `score` **tidak** bisa disentuh dari console (terverifikasi — `typeof window.score` = `undefined`, seluruh game terbungkus IIFE, hook sudah dibuang).

Tapi kartunya tetap dibuat sepenuhnya di sisi klien, tanpa server. Orang yang niat masih bisa memalsukan gambarnya. Untuk kampanye komunitas berbasis kebanggaan, ini **wajar dan tidak perlu diperbaiki**. Tapi kalau nanti ada **leaderboard atau hadiah**, model ini tidak menahan apa pun — dan saat itu verifikasi sisi server jadi wajib, bukan opsional.

---

## 6 · Yang sudah kuat — jangan dirombak

Premortem yang jujur harus menyebut ini juga, supaya tidak ada yang dibongkar padahal sudah benar.

| Aspek | Bukti terukur |
|---|---|
| **Performa** | **0,797 ms/frame** saat fase boss, heap **5,9 MB**. Anggaran satu frame 16,7 ms — jadi terpakai di bawah 5%. Ada ruang besar untuk HP kelas bawah. |
| **Integritas aset** | **38/38 sprite** termuat, nol gagal (`__spr()`). |
| **Pengerasan produksi** | Hook diagnosa terbuang, `score` tak terjangkau global, cangkang terkunci (Esc ditelan, tombol keluar `display:none`, ada jaring 600 ms). |
| **Fallback berlapis** | Video → gambar; BGM katalog → chiptune sintesis; sprite → gambar kode. Tidak ada satu pun kegagalan aset yang bisa mematikan game. |
| **CORS avatar** | Sudah diuji dari origin http nyata dan lolos; `crossOrigin='anonymous'` + fallback placeholder. |
| **Kartu bagikan** | Ter-render **1600×900**, kanvas tidak tercemar, blob terbentuk dalam ~100 ms. |
| **Loop audio** | Loop 16 bar dengan sambungan **0,991** (lebih halus dari batas bar biasa 2,273). |
| **Ketahanan loop** | Watchdog 400 ms menyalakan ulang rAF; `setPointerCapture` dibungkus try/catch. |

Arsitektur "satu berkas, nol dependensi, semua tertanam" adalah keputusan yang tepat untuk kasus ini — semua kelemahan di §3.3 adalah soal **cara memuat**, bukan soal arsiteknya salah.

---

## 7 · Urutan kerja yang saya sarankan

Diurut berdasarkan *(dampak terhadap kegagalan) ÷ (biaya)*. Tiga teratas semuanya di bawah satu jam.

### Sebelum deploy — ✅ SELESAI 16 Agustus 2026

| # | Pekerjaan | Rujukan | Status |
|---|---|---|---|
| 1 | `SITE_URL` bisa disetel lewat variabel lingkungan + peringatan besar di log build | §2.4 | ⚠️ **separuh** — lihat catatan |
| 2 | `_headers` menyebut `/` dan `/index.html`; `og.jpg` di-cache 24 jam | §3.2 | ✅ |
| 3 | `{once:true}` dibuang dari listener keydown | §4.1 | ✅ |
| 4 | `<meta charset="utf-8">` ditambahkan ke berkas sumber (offset byte 388) | §4.2 | ✅ |
| 5 | `netlify.toml` dibuat; `dist/` tetap tidak dilacak (artefak build) | §3.1 | ✅ |
| 6 | Layar muat disisipkan, dilepas begitu 38 sprite siap | §3.3 | ✅ |

> ⚠️ **Nomor 1 belum benar-benar tuntas dan hanya kamu yang bisa menuntaskannya.**
> Domain Netlify aslinya belum diketahui, jadi nilai bawaannya masih tebakan.
> Sekarang build mencetak peringatan besar setiap kali domain masih tebakan,
> dan domain bisa disetel tanpa menyunting berkas:
> ```
> SITE_URL=https://domain-asli.netlify.app python build-dist.py
> ```
> atau lewat Netlify → Site settings → Environment variables. **Sampai itu
> dilakukan, kartu pratinjau X tetap berisiko rusak.**

**Yang diverifikasi setelah perbaikan** (Chromium, server lokal, sumber dan build produksi):

| Uji | Hasil |
|---|---|
| Mulai lewat keyboard, ronde 1 · 2 · 3 | `play` · `play` · `play` — dulu ronde 2 dan seterusnya beku |
| Encoding halaman | `UTF-8`, judul dan `· score` bersih (dulu `â€”` dan `Â·`) |
| Layar muat terlepas | ya, bahkan saat `visibilityState==='hidden'` |
| Kanvas pada viewport 844×390 | 693×390, rasio **1,778** (16:9 tepat), muat penuh |
| Hook diagnosa di produksi | 0 |
| Sintaks kedua build | `node --check` lolos untuk semua blok skrip |
| `SITE_URL` lewat env | menang atas bawaan, garis miring akhir dirapikan |

**Dua jebakan yang ditemukan justru saat memperbaiki** — keduanya sudah ditangani dan dicatat sebagai komentar di kode supaya tidak terulang:

1. **Layar muat sempat memakai `requestAnimationFrame`.** rAF **berhenti total** saat tab tersembunyi — terukur: rAF nol callback, `setTimeout` tetap jalan. Skenario nyatanya bukan teori: pemain mengetuk tautan dari X lalu berpindah aplikasi selagi 1,24 MB mengalir; kalau sprite selesai decode selagi tersembunyi, rantai rAF sudah mati dan **layar muat tidak pernah terlepas** — game terkunci permanen di balik overlay. Diganti ke `setTimeout`, pola yang sama dengan watchdog 400 ms yang memang sudah ada di berkas ini.
2. **Komentar CSS sempat memuat nama tag skrip secara literal.** Browser aman (isi `<style>` bersifat raw-text), tapi `build-dist.py` dan alat lain memindai berkas ini dengan regex — dan `node --check` benar-benar gagal karena mengurai CSS sebagai JS. Aturannya sekarang tertulis di kode: jangan pernah menulis nama tag itu secara literal di komentar mana pun dalam berkas ini.

**Blok kode yang disisipkan wajib berada di ATAS komentar `// Hook diagnosa`.** `build-dist.py` membuang segala sesuatu antara komentar itu dan `var pending=false;` — apa pun yang diselipkan di antaranya **lenyap diam-diam di build produksi**. Pelepas layar muat sempat salah taruh di sana dan nyaris tidak ikut tayang.

### Sebelum kampanye — menentukan hasil

| # | Pekerjaan | Rujukan | Catatan |
|---|---|---|---|
| 7 | **Fitur klaim banner** | §2.1 | Inti kampanye. Pipeline-nya sudah ada, tinggal di-port |
| 8 | **Intro Guide** | §5.1 | Font & `drawText()` sudah siap, nol aset baru |
| 9 | Kartu bagikan untuk layar kalah | §2.2 | `buildCard()` tinggal diberi varian kalah |
| 10 | Empat titik analitik | §2.3 | Tanpa ini kampanye berikutnya menebak lagi |

### Setelah rilis — perapian

| # | Pekerjaan | Rujukan |
|---|---|---|
| 11 | Muat malas video layar akhir (−600 KB muatan awal) | §3.3 |
| 12 | Buang komentar JS dari build produksi | §4.3 |
| 13 | Tambahkan CSP | §3.4 |
| 14 | Konfirmasi teks flavor layar kalah | §5.2 |
| 15 | Putuskan `middle.rar` (sprite musuh sedang revisi, belum terpakai) | handoff §9 |
| 16 | Keluarkan `.media/` 29 MB dari git (repo `.git` sudah 56 MB) | — |

---

## 8 · Catatan metode

**Yang saya uji sendiri di browser sungguhan** (server lokal, Chromium, berkas sumber dan build produksi): bug keyboard main-ulang, jalur sentuh sebagai pembanding, alur menang penuh sampai boss mati (skor 3.650), alur kalah dan isi tombolnya, pembuatan kartu bagikan, biaya frame dan heap, pemuatan sprite, keterjangkauan `score` di produksi, mojibake charset.

**Yang saya ukur di berkas, bukan di browser:** ukuran gzip/brotli, isi `_headers`, dimensi `og.jpg`, status gitignore, sisa hook dan komentar di `dist/`, jejak `.media` di git.

**Yang belum bisa diuji dan tetap jadi risiko terbuka:**
- **In-app browser X** — tidak tersedia di mesin ini. Ini lingkungan yang paling menentukan bagi kampanye, dan yang paling ketat soal autoplay video, Web Share, dan unduhan berkas. Semua fallback sudah dipasang, tapi belum ada yang membuktikannya di sana.
- **iOS Safari** — khususnya autoplay video data-URI di layar akhir, dan `a.download` pada blob URL di tombol Unduh.
- **Kecepatan muat sungguhan di 4G** — angka di §3.3 dihitung dari ukuran berkas, bukan diukur di jaringan seluler nyata.

Tiga hal itu paling murah diuji dengan cara yang sama seperti sebelumnya: deploy ke Netlify, buka tautannya dari DM X di HP sungguhan.
