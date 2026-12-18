# FAYYAXO Social Media Downloader

Version 0.1 — pehla APK test version.

## GitHub par APK kaise banega

Repository mein ye 3 cheezein honi chahiye:

1. `main.py` — app ki screen aur download wala code
2. `buildozer.spec` — app ka naam, package aur permissions
3. `.github/workflows/build.yml` — GitHub ko APK banane ka hukam

Sirf pehli 2 files se APK nahi banta. Teesri file upload/push hote hi
GitHub Actions khud build shuru kar dega.

Build mukammal ho jaye to GitHub repository ke **Actions** tab mein
latest run kholo. Neeche **Artifacts** mein
`FAYYAXO-Social-Media-Downloader-APK` milega — usay download karo,
andar APK hoga.

Agar build fail ho jaye to Actions run ki laal (red) wali screen ki
photo bhej do, wahi se masla theek karenge. Password ya token kabhi
chat mein mat bhejna.
