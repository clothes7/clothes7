# Tom's 3D Cards v1.9.42 - build notes (untested on a device)

## What this package is
Helper scripts used for the v1.9.40 -> v1.9.42 card passes, plus before/after images.
It is NOT the full app source: the app was rebuilt by earlier agents and its project
source is not in this workspace. v1.9.42 is the APK itself (assets + classes.dex).
The APK is 192 MB, too big to attach: download it from the direct link below.

APK (v1.9.42, debug-signed, versionCode 161130077):
https://tomsdl-r42-f5a3e2.ssjhu3065.workers.dev/dl/d0d0654cb8b4cec87f6c9e835bf2bb2c/Toms-3DCards-v1.9.42.apk
SHA-256 30fefc76678fb55d3f108b620dabb88653a577512bf974e5905c8171d328ed3a
This is the only build: it is signed with the standard Android debug key (uber-apk-signer 1.3.0),
so it is both the "debug" and the installable APK. No release key exists or was used. No release/
production build was made. No signing keys or secrets are in this package.

## Scripts (scripts/)
- build.py: takes the previous APK, enhances scan cards (levels, colour +30%, sharpen: enh.py),
  regenerates thumbs, bumps versionCode/versionName in the binary manifest, rezips without META-INF.
- enh.py: the card enhancement function (Pillow).
- orbidx.py / match.py: ORB + RANSAC (OpenCV) matching of scan cards to wiki PNGs.
- remaster.py: builds a card from a wiki render on a soft background using card 170 as the frame template.
- sr.py: tiled EDSR x2 test (not shipped; model EDSR_x2.pb from github Saafke/EDSR_Tensorflow).
Sign: java -jar uber-apk-signer-1.3.0.jar --apks X.apk --out DIR --allowResign
Scripts expect /tmp/w with the APK and cand.json (wiki image list from the outfit7talkingfriends.fandom.com API).

## Missing / not included
- A4 print PDF (TomsCards-A4-print-300dpi.pdf, 20 pages, 3x3 cards 60x80 mm, cut marks): the file was lost
  when the old workspace was wiped. It can be regenerated from the cards in the APK on request.
- Original 900x1200 card art: gone; shipped cards are 450x600.

## Licence / source caveats
- Talking Tom and Friends characters, logo, backgrounds and renders are Outfit7 / Talking Tom and Friends
  intellectual property. This is a fan project for personal use. Do not publish the repo publicly
  or distribute the APK; keep the GitHub repo private.
- 23 cards use renders taken from the Talking Tom and Friends fandom wiki (outfit7talkingfriends.fandom.com),
  whose files are the publishers' game assets, not freely licensed. Colourised scan cards derive from the
  original card scans. Check licensing before any wider sharing.
- Colourisation used Zhang et al. ECCV16 (Caffe model) and EDSR x4 upscaling (earlier passes); model files not included.
