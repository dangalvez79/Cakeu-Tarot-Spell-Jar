# Cakeu Tarot — Spell Jars (Landing Page)

This is a simple static landing page inspired by your design. It includes a small Python script that serves the folder on your LAN and generates `qr.png` (pointing to the local URL) so clients can scan the QR code to open the page on their phones.

## Quick start (local, accessible from other devices on same Wi‑Fi)

1. Make sure you have Python 3 and pip:
   - macOS: Python 3 is usually available as `python3`
2. Install required Python packages:

   ```bash
   python3 -m pip install -r requirements.txt
   ```

3. Run the helper script (default port 8000):

   ```bash
   python3 scripts/serve_and_qr.py
   ```

   The script will:
   - detect your local LAN IP
   - generate `qr.png` that points to `http://<your-lan-ip>:8000/`
   - print an ASCII QR in your terminal
   - start a local HTTP server bound to `0.0.0.0:8000`

4. Scan the generated `qr.png` (or the ASCII QR) from your phone while on the same network — it will open the page.

## Public hosting (optional)

If you want the QR to work outside your local network, deploy the static site (the project root) to GitHub Pages, Netlify, Vercel, or any static hosting provider. Then regenerate the QR pointing to the deployed URL.

## Notes

- The default site uses `qr.png` in the project root. The helper script overwrites that file each run.
- If your phone can't access the URL, check that the phone is on the same Wi‑Fi and there are no firewall/guest network restrictions.

If you'd like, I can add a GitHub Actions workflow to automatically deploy to GitHub Pages and update the QR to point to the public URL. Let me know if you prefer that option.

## Customization

- Replace the hero title or background by editing `index.html` and `css/styles.css`.
- To use your attached artwork as the background, put the image file in `assets/` and refer to it in `css/styles.css` (example: `background-image: url("../assets/hero-bg.jpg");`).
- If you deploy publicly, re-run `scripts/serve_and_qr.py` with the public URL to generate a QR that points to the hosted site.

## Publish on GitHub Pages (quick public hosting)

1. Create a GitHub repository and push this project to it (set the default branch to `main`).
   - git init
   - git add .
   - git commit -m "Initial site"
   - git remote add origin git@github.com:<your-username>/<repo>.git
   - git push -u origin main

2. The included GitHub Actions workflow (`.github/workflows/deploy.yml`) will run on push to `main` and publish the repository root to the `gh-pages` branch.

3. Your site will be available at: `https://<your-username>.github.io/<repo>/` (GitHub may take a minute to publish).

4. Generate a QR for the public URL with the helper script:

   ```bash
   python3 scripts/gen_qr.py https://<your-username>.github.io/<repo>/ qr_public.png
   ```

If you want, I can add a small GitHub Actions job to auto-generate `qr_public.png` after a successful deployment and commit it to the repo or publish it to the deployed site — tell me if you'd like that automated.
