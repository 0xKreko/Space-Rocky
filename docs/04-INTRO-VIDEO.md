# SpaceRocky — Video Intro

**Kreko (@0xKreko)** · 16 Agustus 2026
Prompt handoff untuk generasi video Grok. Dual-purpose: intro sebelum gameplay **dan** materi teaser peluncuran X.

---

## Pembacaan brief — tolong dikoreksi kalau meleset

Instruksi bos menyandingkan dua hal yang terdengar beda gaya: **"pixel seperti game"** dan **"referensi Rocky dari lukisan"** (golem batu raksasa berkobar yang dilampirkan untuk layar menang/kalah). Ini cara saya baca supaya keduanya tidak saling menghapus:

- **Rendering-nya pixel art** — bahasa visual yang sama dengan game: piksel tegas, palet terbatas, tanpa anti-aliasing.
- **Desain Rocky di dalamnya tetap golem itu** — badan batu bersudut, retakan menyala amber, mata bercahaya, rune di dada. Bukan direduksi jadi blob piksel generik; diterjemahkan ke bahasa piksel, bukan diganti.

Jadi lukisan itu dipakai sebagai **referensi karakter**, bukan referensi gaya render penuh. Preseden ini sudah ada di project: Rocky sudah tampil di dua skala berbeda — pilot kecil di kokpit saat main, golem raksasa di layar akhir. Video intro ini menjembatani keduanya.

## Kenapa 4 shot terpisah, bukan satu video panjang

Video menang/kalah yang sudah bos generate lewat Grok sebelumnya (`grok-video-*.mp4`) semuanya **mendarat di ~6 detik**. Itu bukan kebetulan — kemungkinan besar itu batas durasi Grok per generate. Jadi intro ini saya pecah jadi **4 shot @±6 detik**, disambung jadi satu urutan ±20–24 detik. Keuntungannya: kalau satu shot hasilnya kurang pas, bos generate ulang shot itu saja — tidak perlu ulang semuanya.

## Referensi gambar yang perlu dilampirkan ke Grok

| Untuk shot | Lampirkan |
|---|---|
| Semua shot | Lukisan golem Kreko (karakter Rocky) |
| Shot 2 khusus | `docs/Assets/reference/ship-ref-12x.png` — kapal yang sudah ada di game, diperbesar 12× dari sprite asli, supaya bentuk & warnanya identik dengan yang pemain lihat saat main |

---

## Style key — tempel di setiap prompt

```
Rendered as chunky retro pixel art, hard-edged pixels, no anti-aliasing, no
smooth gradients, limited colour palette, dithering instead of blending —
in the style of a 16-bit era JRPG cutscene or a modern pixel-art game intro
(Eastward, Sea of Stars). NOT low-detail 8-bit; rich chunky pixel-art
illustration with cinematic lighting and depth.

Palette, use ONLY these colours: void black-plum #070405, deep plum #5A3D49,
mid plum #825A6D, pale plum-lavender #9E8B92, warm gold #E9C46A, crimson-red
#C0302A, off-white #ECECEC, pale cyan-glass #7BC8E1.

no text, no letters, no watermark, no logos, no UI, no subtitles.
Landscape, 1920x1080.
```

## Blok identitas Rocky — tempel di setiap prompt

```
ROCKY — a colossal living stone golem. Massive angular boulder body with deep
cracks running through it, hard faceted planes like broken granite, molten
amber-gold light (#E9C46A) glowing out from every crack. Two bright glowing
eyes set deep in a shadowed head. A glowing geometric rune burning on his
chest. Heavy, ancient, silent. No face beyond the eyes, no mouth.
```

---

## SHOT 1 — Ancaman (0:00–0:06)

Cold open. Belum ada Rocky. Menetapkan suasana sebelum karakternya muncul — sama seperti referensi asli yang membuka dengan boot sequence sebelum menunjukkan siapa yang main.

```
[STYLE KEY]

A massive black rift tears open in a starfield, a violet-white ring of energy
pulsing at its edge, pulling faint dust and debris toward its centre. Deep
void-plum background (#070405) with scattered pixel-dot stars. The rift grows
almost imperceptibly larger over the shot — slow, ominous, patient. No ship,
no character, empty threatening space.

Camera holds static, dead centre on the rift. Duration 6 seconds.
```

## SHOT 2 — Ignition (0:06–0:12)

Rocky sebagai pilot, persis seperti tampilannya di dalam game. **Lampirkan `ship-ref-12x.png`.**

```
[STYLE KEY]
[BLOK ROCKY]

Extreme close-up on a small battered spacecraft's cockpit window, matching
the attached ship reference exactly in silhouette and colour — pale
lavender-white hull, dark cockpit glass. Inside the glass, completely dark
at first. Then Rocky's two eyes ignite one by one, molten gold-amber light
flooding out through the cockpit glass. The glowing chest rune reflects
faintly on the inside of the glass. Twin thruster ports behind the ship
flicker once, then hold a steady gold glow.

Camera holds static, centred on the cockpit. Duration 6 seconds.
```

## SHOT 3 — Peluncuran (0:12–0:18)

```
[STYLE KEY]

The same small spacecraft launches off a cracked rocky platform, thrusters
flaring bright gold-amber, kicking up pixel-art dust and debris. The ship
tilts up and streaks away from camera into the starfield, trailing a bright
particle exhaust. Camera pans hard to follow the launch, ending on the ship
as a small bright silhouette against deep void-plum space.

Fast, propulsive camera motion. Duration 6 seconds.
```

## SHOT 4 — Ke Medan Tempur (0:18–0:24)

```
[STYLE KEY]

Wide shot: the small spacecraft flies fast through a dense field of tumbling
crystal asteroids (deep plum, faceted, faintly glowing edges), meteors
trailing gold-orange fire, silhouettes of enemy ships in the distance. The
violet rift from Shot 1 glows on the horizon, larger now, watching. The
ship weaves between obstacles, thrusters blazing.

Camera tracks alongside the ship at speed. Duration 6 seconds.
```

---

## Cara menyambung

Render keempat shot terpisah, lalu satukan berurutan (Shot 1→2→3→4) tanpa transisi — potongan keras antar-shot itu sengaja, meniru gaya referensi asli. Kalau mau musik latar, chiptune aksi yang sama dengan yang sudah terpasang di game akan menyambungkan identitasnya.

## Catatan teknis

**Ukuran berkas bukan masalah di sini.** Video intro ini **tidak perlu ditanam ke `blackhole-mockup.html`** — beda dari layar menang/kalah yang harus muat di anggaran 5 MB karena dibuka dari tautan X. Intro video ini pemakaiannya di luar bundle: diputar sekali di awal (host terpisah / lazy-load), atau jadi materi teaser X yang diunggah langsung ke platform. Jadi tidak perlu kompresi seagresif kemarin.

**Kalau nanti mau dipasang di dalam game sebagai intro sungguhan** (sebelum gerbang mulai), kabari saya — perlu diputuskan dulu apakah ditanam (kena anggaran 5 MB, perlu dikompresi seperti kemarin) atau dimuat terpisah saat halaman dibuka (lebih besar boleh, tapi butuh loading state).

**Ini bukan pengganti Intro Guide.** Intro Guide (tutorial tiga aturan mematikan: rift instant-death, tembakan tidak bisa ditahan, senjata sementara) tetap item terpisah di daftar kerja — itu berbasis teks/ikon di kode, bukan video, karena harus dibaca ulang tiap kali pemain baru datang tanpa menunggu render.
