"""Bangun berkas produksi dari prototipe.

docs/blackhole-mockup.html adalah halaman DOKUMENTASI: ada prosa Indonesia,
panel diagnosa, kolom uji avatar, dan hook window.__* yang bisa dipakai curang
(__heal, __summonBoss, __equip). Semua itu tidak boleh ikut tayang.

Skrip ini mengubahnya jadi dist/index.html — game saja, layar penuh, tanpa hook.
Sengaja transformasi otomatis, bukan salinan tangan: begitu prototipenya
diperbarui, jalankan ulang dan hasilnya ikut, tidak pernah melenceng.

Jalankan:  python build-dist.py
"""
import re, os, base64, io, shutil

SRC = os.path.join('docs', 'blackhole-mockup.html')
OUT_DIR = 'dist'
OUT = os.path.join(OUT_DIR, 'index.html')

# --- domain produksi; dipakai kartu pratinjau X (og:image / twitter:image) ---
# Kalau nilai ini salah, tautan di X tampil TANPA gambar dan kehilangan sebagian
# besar daya kliknya — kegagalan senyap yang baru ketahuan setelah diposting.
# Netlify sering menempelkan sufiks acak kalau nama situsnya sudah dipakai, jadi
# jangan berasumsi; salin domain yang benar-benar tertera di dasbor.
#
# Utamakan variabel lingkungan supaya berkas ini tidak perlu disunting tiap kali
# (dan supaya Netlify bisa menyetelnya lewat Site settings > Environment):
#     SITE_URL=https://domain-asli.netlify.app python build-dist.py
PLACEHOLDER_URL = 'https://spacerocky.netlify.app'
_ENV_URL = os.environ.get('SITE_URL', '').strip().rstrip('/')
SITE_URL = _ENV_URL or PLACEHOLDER_URL
# Peringatan dipicu oleh "tidak ada yang menyetel", BUKAN oleh nilainya kebetulan
# sama dengan placeholder. Domain aslinya ternyata memang spacerocky.netlify.app
# (dikonfirmasi live 26 Agustus, HTTP 200 di / dan /og.jpg), jadi membandingkan
# nilai akan memekik selamanya pada build yang justru sudah benar — dan
# peringatan yang selalu menyala adalah peringatan yang berhenti dibaca.
SITE_URL_SET = bool(_ENV_URL)

src = open(SRC, encoding='utf-8').read()
before = len(src)

# ---------------------------------------------------------------- 1. hook diagnosa
i = src.find('  // Hook diagnosa (pengujian; tidak memengaruhi permainan).')
j = src.find('  var pending=false;')
assert i > 0 and j > i, 'blok hook tidak ditemukan'
hooks = src[i:j]
n_hooks = len(re.findall(r'window\.__\w+\s*=', hooks))
src = src[:i] + '  // (hook diagnosa dibuang di build produksi)\n\n' + src[j:]
print(f'  hook diagnosa dibuang: {n_hooks} fungsi, {len(hooks)} char')

# ---------------------------------------------------------------- 2. judul & meta sosial
head_extra = f'''<meta charset="utf-8">
<meta name="description" content="Wake the rift. A 90-second arcade run starring Rocky, mascot of Seismic. Play free in your browser.">
<meta name="theme-color" content="#070405">
<meta property="og:type" content="website">
<meta property="og:title" content="SpaceRocky">
<meta property="og:description" content="Wake the rift. A 90-second arcade run starring Rocky, mascot of Seismic.">
<meta property="og:url" content="{SITE_URL}/">
<meta property="og:image" content="{SITE_URL}/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="SpaceRocky">
<meta name="twitter:description" content="Wake the rift. A 90-second arcade run starring Rocky, mascot of Seismic.">
<meta name="twitter:image" content="{SITE_URL}/og.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' fill='%23070405'/%3E%3Crect x='4' y='5' width='8' height='6' fill='%23E9C46A'/%3E%3C/svg%3E">
'''
src = src.replace('<title>SpaceRocky — Pixel Prototype</title>',
                  '<title>SpaceRocky</title>\n' + head_extra, 1)

# ------------------------------------------------- 2b. buang prosa dari DOM
# Menyembunyikan lewat CSS sudah cukup secara tampilan, tapi teksnya masih
# terbaca lewat View Source: catatan pengembangan berbahasa Indonesia, nama
# Kreko, dan id trek katalog. Elemen di bawah ini TIDAK punya id yang dipegang
# skrip game, jadi aman dibuang seluruhnya. Yang punya id (.statrow, .meter,
# .actions) tetap tinggal dan cukup disembunyikan.
_before_len = len(src)
for _pat in (r'\n\s*<header>.*?</header>',
             r'\n\s*<p class="note".*?</p>',
             r'\n\s*<div class="tw">.*?</table></div>',
             r'\n\s*<footer>.*?</footer>'):
    src = re.sub(_pat, '', src, flags=re.S)
print(f'  prosa dokumentasi dibuang dari DOM: {_before_len - len(src)} char')

# Placeholder kolom uji avatar adalah satu-satunya teks Indonesia yang tersisa
# di DOM. Elemennya tetap ada (skrip memegang id-nya), teksnya saja dikosongkan.
src = re.sub(r'placeholder="Tempel URL[^"]*"', 'placeholder=""', src)

# ---------------------------------------------------------------- 3. CSS produksi
prod_css = '''
  /* ---------- lapisan produksi ----------
     Prosa dokumentasi, panel diagnosa, dan kolom uji avatar disembunyikan,
     BUKAN dihapus dari DOM: skrip game memegang referensi ke sebagian id-nya,
     dan menghapusnya berarti menulis ulang penanganan input menjelang rilis.
     Menyembunyikan memberi hasil yang sama tanpa risiko itu. */
  .wrap > *:not(.stage){ display:none !important; }
  .wrap{ padding:0 !important; max-width:none !important; gap:0 !important; }
  body{ overflow:hidden; background:#000; }
  body.shell .shellExit{ display:none !important; }   /* tidak ada jalan keluar dari game */
'''
src = src.replace('</style>', prod_css + '</style>', 1)

# ---------------------------------------------------------------- 4. skrip cangkang produksi
prod_js = '''
<script>
/* Cangkang produksi: game selalu layar penuh, tidak bisa dikeluarkan.
   Fullscreen API + kunci orientasi butuh gestur pemain, jadi keduanya
   dipicu lewat tombol cangkang yang sudah ada pada sentuhan pertama —
   sentuhan yang sama yang memulai permainan dan membuka audio iOS. */
(function(){
  var b=document.body;
  b.classList.add('shell');
  var btn=document.getElementById('shellBtn');
  function kick(){
    try{ if(btn) btn.click(); }catch(e){}
    document.removeEventListener('pointerdown',kick,true);
    document.removeEventListener('keydown',kick,true);
  }
  document.addEventListener('pointerdown',kick,true);
  document.addEventListener('keydown',kick,true);

  /* Esc ditelan sebelum sampai ke handler game — kalau lolos, cangkang mati
     dan halaman berubah jadi kerangka dokumentasi yang kosong. */
  window.addEventListener('keydown',function(e){
    if(e.key==='Escape') e.stopImmediatePropagation();
  },true);

  /* Jaring: apa pun yang melepas kelas shell, kembalikan. */
  setInterval(function(){ if(!b.classList.contains('shell')) b.classList.add('shell'); },600);
})();
</script>
'''
src = src.rstrip() + '\n' + prod_js
open(os.path.join(OUT_DIR, 'index.html') if os.path.isdir(OUT_DIR) else OUT, 'w',
     encoding='utf-8', newline='') if False else None

os.makedirs(OUT_DIR, exist_ok=True)
open(OUT, 'w', encoding='utf-8', newline='').write(src)

# ---------------------------------------------------------------- 5. gambar pratinjau X
m = re.search(r"var END_IMG_WIN='([A-Za-z0-9+/=]+)'", src)
assert m, 'END_IMG_WIN tidak ketemu'
open(os.path.join(OUT_DIR, 'og.jpg'), 'wb').write(base64.b64decode(m.group(1)))

# ---------------------------------------------------------------- 6. header Netlify
# Netlify mencocokkan PATH PERMINTAAN, bukan berkas yang akhirnya disajikan.
# Orang yang datang dari X membuka "/", bukan "/index.html" — versi lama aturan
# ini cuma menyebut /index.html, jadi Cache-Control-nya tidak pernah kena untuk
# satu pun pengunjung sungguhan, dan perbaikan bisa tertahan di cache tanpa
# ketahuan (tidak ada analitik yang akan memberi tahu). Kedua path disebut.
open(os.path.join(OUT_DIR, '_headers'), 'w', encoding='utf-8', newline='').write(
    '/*\n'
    '  X-Content-Type-Options: nosniff\n'
    '  Referrer-Policy: strict-origin-when-cross-origin\n'
    '\n'
    '/\n'
    '  Cache-Control: public, max-age=0, must-revalidate\n'
    '\n'
    '/index.html\n'
    '  Cache-Control: public, max-age=0, must-revalidate\n'
    '\n'
    # Gambar pratinjau boleh di-cache lama: isinya hanya berubah kalau key art
    # menang berubah, dan X sendiri meng-cache-nya di sisi mereka.
    '/og.jpg\n'
    '  Cache-Control: public, max-age=86400\n'
)

print(f'  dist/index.html  {os.path.getsize(OUT)/1048576:.2f} MB  (sumber {before/1048576:.2f} MB)')
print(f'  dist/og.jpg      {os.path.getsize(os.path.join(OUT_DIR,"og.jpg"))/1024:.0f} KB')
print('  dist/_headers    ditulis')
print(f'  domain           {SITE_URL}')

if not SITE_URL_SET:
    print()
    print('  ' + '!' * 66)
    print('  !!  DOMAIN MASIH TEBAKAN — kartu pratinjau X akan rusak kalau salah.')
    print('  !!  Tautan tanpa gambar kehilangan sebagian besar daya kliknya.')
    print('  !!')
    print('  !!  Sebelum kampanye, bangun ulang dengan domain sungguhan:')
    print('  !!      SITE_URL=https://domain-asli.netlify.app python build-dist.py')
    print('  !!  atau setel SITE_URL di Netlify > Site settings > Environment.')
    print('  ' + '!' * 66)
