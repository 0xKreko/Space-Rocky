# SpaceRocky

Game arcade luar angkasa berbasis web untuk komunitas **Seismic**, dibintangi **Rocky** sang maskot.
Dibangun oleh **Kreko ([@0xKreko](https://x.com/0xKreko))**.

---

## Mulai dari sini

**Baru di project ini? Baca [`docs/SESSION-HANDOFF.md`](docs/SESSION-HANDOFF.md) lebih dulu — semuanya ada di situ.**

## Coba prototipenya sekarang

Buka berkas ini langsung di browser, klik dua kali sudah jalan:

```
docs/blackhole-mockup.html
```

> Nama berkasnya historis — awalnya cuma demo mekanik blackhole, sekarang sudah jadi prototipe game utuh yang bisa menang dan kalah. Tidak butuh server, tidak butuh `npm install`. Semuanya satu berkas ±1,5 MB, sprite/musik/key art menang-kalah tertanam di dalamnya.

**Kontrol:** seret di kiri layar untuk terbang · ketuk tombol kanan bawah untuk menembak · atau `WASD` + `Spasi` di desktop. Nyalakan volume — ada efek suara.

## Peta berkas

| Lokasi | Isi |
|---|---|
| `docs/SESSION-HANDOFF.md` | **Dokumen utama.** Konsep, keputusan terkunci beserta alasannya, kondisi sekarang, daftar kerja |
| `docs/blackhole-mockup.html` | Prototipe yang bisa dimainkan. Satu berkas, tanpa dependensi |
| `docs/01-REVERSE-ENGINEERING.md` | Pembedahan game referensi + analisis hambatan |
| `docs/02-ASSET-HANDOFF-PROMPTS.md` | Spesifikasi aset yang digambar Kreko |
| `docs/Assets/` | Aset jadi dari Kreko (saat ini: latar nebula) |
| `docs/ref-frames/` | Cuplikan frame game referensi |
| `docs/reference/` | Implementasi klaim banner dari project lama, untuk di-port |

## Status

Prototipe mekanik **berjalan dan terverifikasi**. Layar akhir bergambar, Intro Guide, port ke stack produksi, dan fitur claim banner **belum dikerjakan** — rinciannya di `docs/SESSION-HANDOFF.md` bagian *Daftar kerja berikutnya*.
