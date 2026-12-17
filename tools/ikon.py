#!/usr/bin/env python3
"""Membuat ikon aplikasi (PWA) dari logo ChemiGo. Butuh Pillow: pip install pillow.
Pakai (dari folder repo): python3 tools/ikon.py"""
from PIL import Image

logo = Image.open('ikon/logo-sumber.png').convert('RGBA')

def buat(ukuran, isi, nama, latar=(255, 255, 255, 255)):
    kanvas = Image.new('RGBA', (ukuran, ukuran), latar)
    s = round(ukuran * isi)
    l = logo.resize((s, s), Image.LANCZOS)
    kanvas.alpha_composite(l, ((ukuran - s) // 2, (ukuran - s) // 2))
    kanvas.convert('RGB').save(f'ikon/{nama}', optimize=True)

buat(192, .86, 'ikon-192.png')
buat(512, .86, 'ikon-512.png')
buat(512, .62, 'ikon-maskable-512.png')   # area aman ikon bulat Android
buat(180, .80, 'apple-touch-icon.png')
buat(48, .94, 'favicon.png')
print('ok')
