# SpaceRocky

Game arcade luar angkasa berbasis web untuk komunitas **Seismic**, dibintangi **Rocky** sang maskot.
Dibangun oleh **Kreko ([@0xKreko](https://x.com/0xKreko))**.

---

## Mulai dari sini

**Baru di project ini? Baca [`HANDOFF.md`](HANDOFF.md) lebih dulu — semuanya ada di situ.**

## Coba prototipenya sekarang

Buka berkas ini langsung di browser, klik dua kali sudah jalan:

```
docs/blackhole-mockup.html
```

> Nama berkasnya historis — awalnya cuma demo mekanik blackhole, sekarang sudah jadi prototipe game utuh yang bisa menang dan kalah. Tidak butuh server, tidak butuh `npm install`. Semuanya satu berkas 51 KB.

**Kontrol:** seret di kiri layar untuk terbang · ketuk tombol kanan bawah untuk menembak · atau `WASD` + `Spasi` di desktop. Nyalakan volume — ada efek suara.

## Peta berkas

| Lokasi | Isi |
|---|---|
| `HANDOFF.md` | **Dokumen utama.** Konsep, seluruh keputusan desain beserta alasannya, daftar kerja |
| `docs/blackhole-mockup.html` | Prototipe yang bisa dimainkan. Satu berkas, tanpa dependensi |
| `docs/01-REVERSE-ENGINEERING.md` | Pembedahan game referensi + analisis hambatan |
| `docs/02-ASSET-HANDOFF-PROMPTS.md` | Spesifikasi aset yang digambar Kreko |
| `docs/Assets/` | Aset jadi dari Kreko (saat ini: latar nebula) |
| `docs/ref-frames/` | Cuplikan frame game referensi |
| `docs/reference/` | Implementasi klaim banner dari project lama, untuk di-port |

## Status

Prototipe mekanik **berjalan dan terverifikasi**. Aset seni, port ke stack produksi, dan fitur claim banner **belum dikerjakan** — rinciannya di `HANDOFF.md` bagian *Daftar Kerja*.
