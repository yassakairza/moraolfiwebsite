"""Membuat versi webp yang ringan dari gambar asli ke folder img/. File asli tidak diubah.
Jalankan dari folder repo: python tools/buat-gambar.py"""
from pathlib import Path
from PIL import Image, ImageOps

AKAR = Path(__file__).resolve().parent.parent
KELUAR = AKAR / "img"
# nama asli -> (nama baru, sisi terpanjang)
DAFTAR = {
    "logo-trimmed.png": ("logo", 1200),
    "IMG_2243.PNG": ("komik-ninja", 1200), "Untitled_Artwork_118.png": ("komik-118", 1200), "Untitled_Artwork_155.png": ("komik-155", 1200),
    "images-transparent.png": ("duo", 900), "mora-olfi-sticker.png": ("stiker-duo", 700), "IMG_0930.png": ("stiker-mora", 500),
    "contact-sticker.png": ("stiker-kontak", 700), "ip-potential-sticker.png": ("stiker-ip", 500), "maze-mora-olfi.png": ("stiker-maze", 500),
    "merchandise-display-red.png": ("merch-merah", 1300), "merchandise-display-orange.png": ("merch-oranye", 1300), "merchandise-art-market-stall.png": ("merch-stand", 1300),
    "jakarnaval-05389.jpg": ("jakarnaval-1", 1600), "exhibition-2.jpg": ("jakarnaval-2", 1600), "exhibition-3.jpg": ("jakarnaval-3", 1600),
    "exhibition-4.jpg": ("jakarnaval-4", 1600), "exhibition-1.jpg": ("jakarnaval-5", 1600), "jakarnaval-05414.jpg": ("jakarnaval-6", 1600),
    "popart-1.jpg": ("popart-1", 1400), "popart-2.jpg": ("popart-2", 1400), "popart-3.jpg": ("popart-3", 1400),
    "kai-1.jpg": ("kai-1", 1400), "kai-2.jpg": ("kai-2", 1400), "kai-3.jpg": ("kai-3", 1400),
    "fki-1.jpg": ("fki-1", 1280), "fki-2.jpg": ("fki-2", 1280), "fki-3.jpg": ("fki-3", 1280), "fki-4.jpg": ("fki-4", 1280),
    "spooky-1.jpg": ("spooky-1", 1400), "spooky-2.jpg": ("spooky-2", 1400), "spooky-3.jpg": ("spooky-3", 1400),
}
KELUAR.mkdir(exist_ok=True)
for asli, (baru, sisi) in DAFTAR.items():
    im = ImageOps.exif_transpose(Image.open(AKAR / asli))
    im.thumbnail((sisi, sisi), Image.LANCZOS)
    alfa = im.mode in ("RGBA", "LA", "P")
    im = im.convert("RGBA" if alfa else "RGB")
    tujuan = KELUAR / f"{baru}.webp"
    im.save(tujuan, quality=82, method=6)
    print(f"{tujuan.name:22} {im.size[0]}x{im.size[1]}  {tujuan.stat().st_size // 1024} KB")
