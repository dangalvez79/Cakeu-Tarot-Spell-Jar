#!/usr/bin/env python3
"""Generate a QR image for an arbitrary URL
Usage: python3 scripts/gen_qr.py <url> [outfile]
Example: python3 scripts/gen_qr.py https://yourname.github.io/repo/ qr_public.png
"""
import sys
try:
    import qrcode
except Exception:
    print("Missing dependency 'qrcode'. Install with: pip install qrcode[pil]")
    sys.exit(1)

if len(sys.argv) < 2:
    print("Usage: python3 scripts/gen_qr.py <url> [outfile]")
    sys.exit(1)

url = sys.argv[1]
outfile = sys.argv[2] if len(sys.argv) > 2 else 'qr_public.png'
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, border=2)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill_color="#2f0f1a", back_color="#ffffff")
img.save(outfile)
print(f"Saved {outfile} -> {url}")
