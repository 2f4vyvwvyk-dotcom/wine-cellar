Anders' Wine Cellar V10

BACK UP FIRST: in your existing app, use Export CSV. Photographs are NOT in CSV. Download important photos individually before changing anything.

UPDATE: In your existing GitHub wine-cellar repository, replace only index.html and sw.js. Keep the manifest, icons, price_collector.py and other files unchanged. Commit changes. Open the site in Safari, refresh, and check the five-tab navigation.

DATA: V10 uses the SAME localStorage key anders_wine_cellar_v1 and IndexedDB database anders_wine_photos as V9. This is designed to preserve existing data on the SAME origin and SAME browser installation. Data migration has not been tested on the user's iPhone. Do not uninstall the app or clear Safari website data.

NEW: Visual wine cards, mobile navigation, storage view, drink/add/rate actions, notes, and full JSON backup including photos.

LIMITATIONS: OCR is still experimental. Automatic weekly pricing still needs the separate GitHub workflow and watchlist. This is a prototype; it has passed JS syntax checks but has not been tested on the user's actual iPhone.
