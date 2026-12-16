# Modular Friends Radio

One HTML5 audio element per document powers every `[data-mf-radio]` view. No autoplay, embedded audio, or paid service. PLAY/PAUSE and NEXT share the same shuffled queue.

Source: https://drive.google.com/drive/folders/1U9dLhBoj3UwKXGvL6SrDRJlKNa8NfhYS (including `sent by artists`). Public read access is required for automatic discovery and downloads. No API secrets are used.

The **Sync Modular Friends Radio** Actions workflow runs daily at 07:17 Asia/Tbilisi (03:17 UTC), on sync-code changes, and through **Run workflow**. It downloads new files only, copies MP3 bytes without conversion, converts original WAV files once to 192 kbps MP3, validates each audio stream, and commits the audio and `tracks.json`. GitHub Pages serves the audio with byte-range support. A failed sync preserves the previous playlist and does not publish partial results.

Use `Artist - Track Title.mp3`, or embedded artist/title tags. New Drive IDs are imported automatically; to replace audio, upload a new file rather than replacing the bytes behind an existing ID. A rename updates displayed fallback metadata on the next sync. Removing a file from the radio folder removes it on the next complete sync (an empty source fails safely). Source WAV files remain unchanged.

The public Drive folder contains the 20 already-created MF-owned copies moved from the older submissions folder on 2026-11-13. No duplicate Drive files were created.


## Vol.1 exclusion policy —16December2026

Owner requested adding the two new Plantlovers Rec Session2 recordings first, then removing identical upcomingVol.1 recordings from radio. Both new originals stay in their existing02—AUDIO folder (1nQTindnKmAfPrQxKeupziiuQ0cIHKYeb); the sync imports the two explicitly approved IDs viaEXTRA_SOURCES, without duplicating/moving Drive originals. Public44-track addition and both newMP3 streams were verified before removal.

`radio/exclusions.json` lists eight audio-verified sourceIDs corresponding to Massive, Pedalboard, NatureEdition1, Plates, Playful, Tech2, Tension and NatureEdition2. Sync filters them before download/playlist rendering, so daily discovery cannot reintroduce them. No coherent identical recording was established in this radio playlist for Spaceone/Leftbank or Absea/Batumi. New recordings352.0s and152.758s matched none of the release references. All44(before removal) sources were compared across separated waveform windows; filenames/durations alone were not used. OriginalDrive files and event/video archives are preserved; only generated radio delivery files/list entries are removed. A missing exclusion policy fails the sync safely; an empty eligible source list preserves the prior playlist. Final expected playlist36(42+2−8).
