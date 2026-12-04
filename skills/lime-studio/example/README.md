# Example: "Your bank account could be emptied overnight" (55 s)

Built from three talking-head clips (start, middle, end; about 4-5 s each) and a voiceover recording. Output: [preview/preview.mp4](../preview/preview.mp4).

## Files
- `bank.js`: every scene, with times on the final voice track. Load it after `lime.js` in `index.html`.
- `phrases.txt`: caption phrases. `[Keyword]` is the heavy word, `~word` is said but not shown, `+word` is shown but not said.
- `units.json`: the voiceover units (source seconds) that `assemble.py` splices between the talking-head clips.

## Beat plan
| Time | Scene | What happens |
|---|---|---|
| 0.0 | TH1 | Hook. A crimson balance card drains $12,480 → $0 on "Emptied". Rack-focus out. |
| 6.0 | Green | Live pill, the real SecurityAffairs article in a browser card, a lime highlighter on the BSI quote, a SOURCE tag. |
| 9.6 | Green | The real X post flies in, an UNVERIFIED stamp lands on "RSA-2048", an "amplified by Elon Musk" pill. |
| 12.9 | Green | A giant lime padlock with an RSA-2048 chip, then tiles for banking, card, password and every website, and a wall of locked sites. |
| 22.5 | Green | The 617-digit key types in, and a counter climbs to "Billions of years". |
| 26.7 | Crimson | Pixel-block wipe. The counter crashes to "3 days" and the padlock cracks. |
| 29.3 | TH2 | A spoofed bank notification and a "payment approved" card, with SPOOFED and NOT YOU stamps. |
| 34.3 | Green | White flash. A fact-check card (no lab named, BSI pending, no proof) and the Reuters quote. |
| 38.9 | Green | Bar chart: RSA-896 (Sep 2026) vs RSA-2048, "still way smaller", with source. |
| 43.2 | Green | DO THIS TODAY checklist. |
| 45.0 | TH3 | Authenticator code with a countdown ring, a passkey card, an SMS code struck out. |
| 49.4 | Green | White flash. A "Stay Secure" series playlist, a shield and a Follow button clicked. Hard stop. |

## Sources shown on screen
- SecurityAffairs (Pierluigi Paganini, Nov 30 2026), "BSI reviews unproven RSA-2048 cracking claim", quoting Reuters and the BSI: https://securityaffairs.com/204348/hacking/bsi-reviews-unproven-rsa-2048-cracking-claim.html
- The original X post by Franz Bruckhoff (Nov 28 2026), as embedded in that article.
- Wikipedia, "RSA numbers": RSA-896 factored in September 2026; RSA-2048 is 617 digits.

The screenshots (`src/*.png`) are captured from those pages at build time with Playwright and are not stored in this repo. Re-capture them for a new build.
