# SpaceRocky — Layar Menang & Kalah

**Kreko (@0xKreko)** · 16 Agustus 2026
Pembedahan referensi + prompt handoff untuk generasi gambar dan video.

---

# 1 · Pembedahan referensi

## 1.1 Urutan MENANG

Diukur dari video referensi (detik dihitung dari akhir permainan):

| Waktu | Kejadian |
|---|---|
| +0,0 dtk | Musuh terakhir hancur. Layar kosong, kapal melayang sendirian |
| +1,5 dtk | Karakter **masuk dari kiri bawah**, berdiri di atas bongkahan batu, kapalnya melayang di belakang kanan |
| +2,0 dtk | Kotak dialog menyapu masuk dari kanan: *"THAT WAS EASY."* |
| +5,5 dtk | **Potong keras** ke ruang arcade |
| +5,6 dtk | Cap merah **"MISSION: ACCOMPLISHED?"** menghantam masuk, sedikit miring, gaya stensil kasar |
| +6,0 dtk | Kotak dialog + dua tombol muncul |

## 1.2 Komposisi layar MENANG

- **Ruangan gelap** dengan dinding panel, lampu langit-langit kecil, dan jendela di kanan yang memperlihatkan luar angkasa — kapal terlihat mengambang di sana
- Karakter **besar di kiri-tengah**, mengisi hampir setengah tinggi layar. Pose **percaya diri**: badan tegap, tangan terlipat, mata menyipit puas
- Cap merah di **kanan atas**, miring ±6°, huruf stensil tebal, ada bingkai kotak khas stempel
- Kotak dialog biru gelap di **kanan tengah**, teks kapital rapat
- Dua tombol sejajar di **kanan bawah**: `EXIT GAME` (aksen merah di kiri) · `TRY AGAIN` (aksen hijau di kanan)

## 1.3 Urutan KALAH

| Waktu | Kejadian |
|---|---|
| +0,0 dtk | Kapal meledak — bola api oranye, lalu kilatan putih |
| +0,8 dtk | Puing dan percikan berhamburan, layar kosong |
| +2,5 dtk | Karakter masuk dari kiri, kotak dialog: *"NOOOOOOOOOOOOO HAPPY... ONLY SAD."* |
| +6,0 dtk | **Potong keras** ke ruang penyimpanan |
| +6,2 dtk | Neon **"GAME OVER"** menyala di dinding |
| +6,8 dtk | Balon ucapan *"EVIL WINS AGAIN"* + dua tombol |

## 1.4 Komposisi layar KALAH

Ini kebalikan yang disengaja dari layar menang, dan itulah kekuatannya:

| | Menang | Kalah |
|---|---|---|
| Ruangan | ruang arcade, ada jendela ke luar angkasa | **ruang penyimpanan buntu**, tanpa jendela |
| Pose | berdiri tegap, tangan terlipat | **duduk merosot di lantai**, kepala tertunduk, lengan terkulai |
| Cahaya | dingin, merata | **neon merah muda tunggal** dari kanan, sisanya nyaris hitam |
| Kapal | terlihat, utuh, melayang | **tidak ada sama sekali** |
| Teks besar | cap merah, agresif | neon, dingin, menyala pelan |

Detail lain di layar kalah: kabinet arcade mati di kiri, kardus bertulis "Storage" di tengah, dinding bata samar, tabung neon terlihat menjuntai di belakang huruf.

**Pelajarannya:** yang membuat layar kalah menampar bukan kata "GAME OVER" — tapi **ruangan tanpa jalan keluar, karakter yang menyerah, dan hilangnya kapal.** Itu yang harus kita pertahankan.

---

# 2 · Yang dipertahankan, yang diganti

| Aspek | Keputusan |
|---|---|
| Struktur beat & komposisi | **Pertahankan** — sudah terbukti bekerja |
| Kontras menang/kalah (terbuka vs buntu, tegak vs merosot) | **Pertahankan** |
| Gaya visual kartun datar | **Ganti** → gaya lukisan dramatis Kreko |
| Karakter 8-Bit | **Ganti** → Rocky |
| Teks *"MISSION: ACCOMPLISHED?"*, *"EVIL WINS AGAIN"* | **Ganti** — itu tulisan Supercell, risiko IP |
| Neon "GAME OVER" | Boleh — frasa generik, tapi perlakuan visualnya harus milik kita |

## Usulan teks pengganti (bahasa Inggris, sesuai aturan game)

**Menang — dipilih bos:** `THE RIFT STILL BREATHES`
Nada menggantungnya sama seperti aslinya: menang, tapi belum selesai.

**Kalah:** `SIGNAL LOST` · `ROCKY DOWN` · `THE RIFT KEEPS WHAT IT TAKES` — belum dipilih.

---

# 3 · Blok identitas Rocky

Dipakai di **semua** prompt di bawah. Diambil dari karya Kreko yang dilampirkan sebagai acuan utama.

```
ROCKY — a colossal living stone golem. Massive angular boulder body with deep
cracks running through it, hard faceted planes like broken granite, molten
amber light glowing out from every crack. Two bright glowing eyes set deep in a
shadowed head. A glowing geometric rune burning on its chest. Heavy, ancient,
silent. No face beyond the eyes, no mouth.
```

> Kalau Rocky resmi Seismic punya bentuk berbeda, ganti blok ini sekali dan seluruh prompt ikut menyesuaikan.

## Acuan gaya — dari karya Kreko

```
Art style: dramatic anime key illustration, digital painting. A single colossal
silhouette backlit by an enormous blazing halo of fire and light. Heavy rim
lighting carving the figure out of darkness. Thousands of glowing embers
floating through the air. Bold black ink outlines over painted rendering.
Deep shadow occupying most of the frame, light concentrated behind the subject.
Low camera angle looking up, making the figure tower. Landscape orientation,
cinematic and reverent.
```

---

# 4 · Prompt gambar — MENANG

```
A colossal living stone golem stands victorious on a mountain of shattered alien
war machines. ROCKY — massive angular boulder body with deep cracks running
through it, hard faceted planes like broken granite, molten amber light glowing
out from every crack, two bright glowing eyes set deep in a shadowed head, a
glowing geometric rune burning on its chest.

Behind him an enormous blazing halo of golden-white light fills the sky like a
detonating star. Below him, a slope of broken alien saucers, twisted hulls and
fallen armored creatures, half-buried in rubble and still burning. His small
battered spacecraft hovers behind his shoulder, scarred but intact, thrusters
still lit. Thousands of glowing embers drift upward through the whole frame.

Art style: dramatic anime key illustration, digital painting, heavy rim lighting
carving the figure out of darkness, bold black ink outlines over painted
rendering, deep shadow occupying most of the frame with light concentrated
behind the subject, low camera angle looking up so the figure towers, composed to the LEFT third of
the frame leaving open sky to the right for on-screen text.

Colour: molten gold and amber against near-black, one cold violet accent from a
distant rift on the horizon.

no text, no letters, no watermark, no signature, no UI, no logos.
Landscape, 1920x1080.
```

# 5 · Prompt gambar — KALAH

Cermin dari yang di atas. Perhatikan tiga pembalikan yang disengaja: **cahaya di depan bukan di belakang**, **sudut kamera dari atas bukan dari bawah**, **kapal hancur bukan utuh**.

```
A colossal living stone golem kneels broken at the bottom of a dead crater.
ROCKY — massive angular boulder body with deep cracks running through it, hard
faceted planes like broken granite, but the light inside the cracks has gone
dim and cold, barely an ember. Two faint dying glows where his eyes were. The
geometric rune on his chest is cracked straight through and dark.

Above him a vast black rift hangs open in the sky, a ring of cold violet light
pulling dust and debris upward into nothing. The wreckage of his spacecraft lies
scattered around him, one broken wing still smoking. Silhouettes of alien
saucers circle intact and untouched high above, watching. Grey ash falls instead
of embers.

Art style: dramatic anime key illustration, digital painting, cold rim lighting
from above pressing down on the figure, bold black ink outlines over painted
rendering, the figure small and low in the frame with crushing empty space above,
high camera angle looking down so the figure is diminished, composed to the LEFT
third of the frame leaving empty space to the right for on-screen text.

Colour: cold violet and ash grey against near-black, the only warm colour a
single fading ember inside his chest.

no text, no letters, no watermark, no signature, no UI, no logos.
Landscape, 1920x1080.
```

---

# 6 · Prompt video — MENANG

Untuk Runway / Kling / Sora. Gerakan **sangat sedikit** — key art yang bernapas, bukan animasi penuh.

```
Slow push-in on a colossal stone golem standing victorious on a mountain of
burning alien wreckage, backlit by an enormous golden halo. Embers drift upward
continuously through the frame. The glow inside his cracks pulses slowly like a
heartbeat. His spacecraft hovers behind him, thrusters flickering. Smoke rises
lazily from the wreckage below. The camera creeps upward almost imperceptibly.
The figure himself does not move.

Cinematic anime key art, heavy rim lighting, deep shadow, molten gold against
near-black. Locked composition, no cuts, no camera shake.
Duration 5 seconds, seamless loop.
```

# 7 · Prompt video — KALAH

```
Slow pull-back from a colossal stone golem kneeling broken at the bottom of a
dead crater, a vast violet rift hanging open in the sky above him. Grey ash
falls steadily through the frame. The dying ember inside his chest fades and
almost goes out, then barely catches again. Dust and debris drift upward toward
the rift. Alien saucers circle silently high above. The figure does not move at
all.

Cinematic anime key art, cold rim lighting from above, crushing empty space,
violet and ash grey against near-black. Locked composition, no cuts.
Duration 5 seconds, seamless loop.
```

---

# 8 · Spesifikasi teknis

**Orientasi: landscape 1920×1080**, sesuai layar game. Rocky sengaja saya taruh di **sepertiga kiri** frame — sisi kanan dibiarkan lapang untuk menaruh teks dan tombol, meniru tata letak referensi.

**Ukuran berkas.** Anggaran bundle kita di bawah 5 MB dan halaman sekarang 551 KB. Dua ilustrasi JPEG kualitas tinggi ±300 KB masing-masing masih aman. Kirim mentahnya, saya yang kompres.

**Pergeseran gaya itu disengaja dan ada presedennya.** Game referensi juga melakukannya — gameplay bergaya piksel, layar akhir bergaya ilustrasi penuh. Jadi lompatan dari pixel art ke lukisan dramatis di layar akhir bukan ketidakkonsistenan, tapi penekanan.

**Teks jangan dibakar ke gambar.** Semua tulisan dan tombol saya gambar di kode supaya bisa diubah tanpa generate ulang, dan supaya tetap tajam di semua ukuran layar. Itu sebabnya tiap prompt diakhiri `no text, no letters`.

**Video opsional.** Kalau versi videonya jadi, saya bisa pakai sebagai latar layar akhir. Tapi ingat: video 5 detik ±800 KB akan menggandakan ukuran halaman. Untuk peluncuran pertama, gambar diam lebih aman — video bisa menyusul, atau dipakai untuk trailer X.

---

# 9 · Urutan

1. **Gambar MENANG** — yang paling sering dilihat dan paling layak di-screenshot untuk kampanye X
2. **Gambar KALAH**
3. Versi video keduanya, kalau bos mau

Begitu gambarnya jadi, saya pasang dengan teks dan tombol digambar di atasnya, lalu bos bisa langsung uji di artifact.
