# Brush the Cats 🐾

A tiny one-page app that reminds me to brush **Cookie** and **Truffle** once a day.

- **Today** — ring showing how many of the two cats are done
- **Per-cat cards** — Brush / Brushed ✓ toggle, last-brushed line with time, 14-day dot strip
- **Streak** — consecutive days where both cats were brushed
- **Daily reminder** — phone push notification at a chosen time, fires even when the page is closed
- All history is saved on the phone (`localStorage`), nothing is uploaded

## Reminder setup (one time)

1. Open this page on the phone in Chrome: `https://ct1730.github.io/cat-brush/`
2. (Recommended) Add to Home screen. On Xiaomi/HyperOS also allow **Autostart** and set
   **Chrome → Battery saver → No restrictions**, else the nudge waits until Chrome is opened.
3. In the "Daily reminder" card pick a time and tap **Turn on** → allow notifications.
4. Tap **Copy reminder code** and paste it to Jarvis on Telegram.

The code carries the phone's push subscription + time; the PC side (`cat-brush-push/`,
Windows Task Scheduler task `CatBrushReminder`) sends the push daily.

## Files

- `index.html` — the whole app (self-contained)
- `sw.js` — service worker: shows the push notification, keeps a received marker in Cache Storage
- `manifest.json`, `icon-192.png`, `icon-512.png` — installable PWA bits
