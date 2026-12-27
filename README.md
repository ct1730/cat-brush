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

## Sender (`cat-brush-push/`, PC side)

```bash
node remind.js --add '<paste code>'   # save/update a phone
node remind.js --status               # devices, local time, last sent day
node remind.js --send-now             # send a test reminder now
node remind.js --dry-run              # show what would go out
node remind.js --remove <tail>        # forget a device
node remind.js                        # normal poll (task runs this every 15 min)
```

The poll compares device-local time in the code's `tz`; it sends once per day at the
chosen time (or up to 4h late if the PC was off), then remembers the day.

## Files

- `index.html` — the whole app (self-contained)
- `sw.js` — service worker: shows the push notification, keeps a received marker in Cache Storage
- `manifest.json`, `icon-192.png`, `icon-512.png` — installable PWA bits
