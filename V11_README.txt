Anders Wine Cellar Version 11

1. Export a CSV backup from your existing app before updating. Save important photos separately.
2. Replace ONLY index.html and sw.js in your existing GitHub repository.
3. Keep manifest, icons, prices and other files unchanged.
4. Open the GitHub Pages URL in Safari and refresh.

Improvements: compact scan results, no huge OCR output by default, blank style instead of assuming red, more targeted OCR on label area, conservative producer/cuvee recognition for Piper-Heidsieck and Frederic Esmonin examples.

LIMITATION: This is still free OCR plus matching rules, NOT a general-purpose visual AI wine recogniser. A wine whose lettering is unreadable by OCR may still fail. No automatic online wine database has been connected. Check every result.

Data stays under the original localStorage key and photo database on the same iPhone and site. Do not delete the installed app or clear website data. JavaScript syntax was checked; actual iPhone scanning was not tested.
