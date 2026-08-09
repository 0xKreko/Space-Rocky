<#
  make-handoff-zip.ps1
  Membuat arsip serah-terima SpaceRocky tanpa node_modules.

  Cara pakai — klik kanan berkas ini > "Run with PowerShell", atau dari terminal:

      .\make-handoff-zip.ps1              # ±275 MB, lengkap dengan kedua video referensi
      .\make-handoff-zip.ps1 -Ringan      # ±35 MB, hanya video "Lose" yang 28 MB
      .\make-handoff-zip.ps1 -TanpaVideo  # ±5 MB, tanpa video sama sekali

  node_modules SELALU dikecualikan — 912 MB, 20.232 berkas, dan bisa dibuat
  ulang kapan saja dengan "npm install".
#>
param(
  [switch]$Ringan,
  [switch]$TanpaVideo
)

$ErrorActionPreference = 'Stop'
$root  = Split-Path -Parent $MyInvocation.MyCommand.Path
$stamp = Get-Date -Format 'yyyy-MM-dd'
$out   = Join-Path (Split-Path -Parent $root) "SpaceRocky-handoff-$stamp.zip"
$stage = Join-Path $env:TEMP "spacerocky-stage-$([guid]::NewGuid().ToString('N').Substring(0,8))"

Write-Host ""
Write-Host "SpaceRocky - menyiapkan arsip serah-terima" -ForegroundColor Cyan
Write-Host ""

# --- daftar yang selalu dibuang -------------------------------------
$buang = @('node_modules', '.git', '.vite', 'dist', 'build')

New-Item -ItemType Directory -Force -Path $stage | Out-Null

Write-Host "  Menyalin berkas..." -NoNewline
$semua = Get-ChildItem -LiteralPath $root -Recurse -File -Force -ErrorAction SilentlyContinue | Where-Object {
  $rel = $_.FullName.Substring($root.Length).TrimStart('\')
  $potong = $false
  foreach ($b in $buang) { if ($rel -like "*\$b\*" -or $rel -like "$b\*") { $potong = $true; break } }
  if ($potong) { return $false }
  if ($_.Name -like '*.tmp.*') { return $false }
  if ($_.Extension -eq '.mp4') {
    if ($TanpaVideo) { return $false }
    if ($Ringan -and $_.Length -gt 50MB) { return $false }
  }
  return $true
}

foreach ($f in $semua) {
  $rel = $f.FullName.Substring($root.Length).TrimStart('\')
  $dst = Join-Path $stage $rel
  $dir = Split-Path -Parent $dst
  if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Force -Path $dir | Out-Null }
  Copy-Item -LiteralPath $f.FullName -Destination $dst -Force
}
Write-Host " $($semua.Count) berkas" -ForegroundColor Green

Write-Host "  Mengompres..." -NoNewline
if (Test-Path $out) { Remove-Item $out -Force }
Compress-Archive -Path (Join-Path $stage '*') -DestinationPath $out -CompressionLevel Optimal
Remove-Item $stage -Recurse -Force
Write-Host " selesai" -ForegroundColor Green

$mb = (Get-Item $out).Length / 1MB
Write-Host ""
Write-Host ("  Arsip : {0}" -f $out)
Write-Host ("  Ukuran: {0:N1} MB" -f $mb) -ForegroundColor Yellow
Write-Host ""
if ($mb -gt 100) {
  Write-Host "  Catatan: di atas 100 MB, jadi terlalu besar untuk lampiran email" -ForegroundColor DarkYellow
  Write-Host "  atau Discord. Kirim lewat Google Drive / WeTransfer, atau jalankan" -ForegroundColor DarkYellow
  Write-Host "  ulang dengan -Ringan supaya video 134 MB itu dilewati." -ForegroundColor DarkYellow
  Write-Host ""
}
