# clothes7: Tom's 3D Cards (fan project, private)

Android app with 180 Talking Tom and Friends style 3D cards, plus a printable A4 card sheet.

**Current version: v1.9.42** (untested on a real device so far).

## Downloads
- Release v1.9.42 holds the APK, `Toms-3DCards-v1.9.42.apk` (SHA-256 `30fefc76678fb55d3f108b620dabb88653a577512bf974e5905c8171d328ed3a`).
- Only one APK exists. It is signed with the standard Android debug key, so it is the installable build and the debug build in one. No separate release-key build was ever made, and no signing key exists.
- `docs/TomsCards-A4-print-300dpi.pdf`: 20 pages, A4, 3x3 cards of 60x80 mm with cut marks, all 180 cards. Print at 100% scale. It was regenerated from the cards in the APK. It has not been test-printed.

## What is in this repo
- `docs/BUILD_NOTES.md`: how v1.9.40 to v1.9.42 were made, and what is missing.
- `scripts/`: the helper scripts for card enhancement, matching and remastering (Python, Pillow, OpenCV).
- `images/`: before/after comparisons.

## Honest limits
- This is not the full app source. The app project was rebuilt by earlier work and its source is not available. The APK is the only complete artifact.
- 23 of the 180 cards are true remasters. The rest are enhanced scans of the original cards, because the original card images (900x1200) are gone. Shipped cards are 450x600.
- Not tested on a real phone.

## Licence
Talking Tom and Friends characters, logos, backgrounds and renders belong to Outfit7. This is a fan project for personal use. 23 cards use renders from the Talking Tom and Friends fandom wiki. Those are game assets, not freely licensed. **This repo must stay private. Do not share or redistribute the APK or the PDF.** Check licensing before any wider sharing. Original code in `scripts/` has no licence granted.
