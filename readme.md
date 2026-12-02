<p align="center">
  <img src="src/assets/bocchifm.png" alt="BocchiFM" width="180">
</p>

<h1 align="center">BocchiFM</h1>

<p align="center">
  <strong>One Rich Presence for all your music.</strong><br>
  A cross-platform bridge between virtually any music app and Discord.
</p>

---

## What is BocchiFM?

BocchiFM is not just another Python script that reads a single music service. It is an **integration layer** that connects your music listening to Discord, no matter where that music comes from.

It uses **ListenBrainz** as the universal source of truth. Any music app, service or device that can submit listens to ListenBrainz — Spotify, Plex, Navidrome, YouTube Music, local players, mobile scrobblers and more — can drive your Discord Rich Presence through BocchiFM.

The result: your Discord profile shows what you are actually listening to, with track, artist, album, high-resolution album art and live playback timestamps, regardless of the player you use.

> **Important:** The Last.fm API key is now a **paid** feature. This is the reason BocchiFM was migrated away from Last.fm to ListenBrainz, which is free, open, and only requires a public username.

## Why BocchiFM?

- **Player-agnostic.** One integration that follows you across apps and devices instead of locking you into a single player.
- **No API keys or paid plans.** ListenBrainz reading endpoints are public and free.
- **High-quality album art.** Covers are resolved from YouTube Music and upscaled to high-resolution thumbnails.
- **Live playback info.** Rich Presence includes track, artist, album and elapsed/remaining time based on track duration.
- **Lightweight.** Runs quietly in the system tray; start and stop it whenever you want.
- **Private by design.** BocchiFM reads your public ListenBrainz profile — no account credentials are stored or sent to Discord.
- **Open and hackable.** Small, readable modules that are easy to extend, replace or self-host.

## Works With Virtually Any Music Source

BocchiFM does not talk to your player directly. It talks to ListenBrainz, so anything that scrobbles there works:

| Source | How it connects |
| --- | --- |
| Spotify | ListenBrainz import/scrobbler integrations |
| Plex / Jellyfin / Navidrome | Built-in or plugin-based ListenBrainz scrobbling |
| YouTube Music | Web Scrobbler and similar extensions |
| Local players | MusicBee, foobar2000, Strawberry and other scrobblers |
| Mobile | Android/iOS scrobblers that submit to ListenBrainz |
| Anything else | Any client that submits listens to the ListenBrainz API |

> If your player can submit listens to ListenBrainz, BocchiFM can display it on Discord.

### Platform support

The integration itself is platform-independent: it only needs HTTP access to ListenBrainz, YouTube Music and the Discord IPC socket. The included launchers and build script target **Windows**, but the Python core runs anywhere Python 3.10+ is available.

## How It Works

```text
┌─────────────────────────────────────────────────────────────┐
│ Music app / service / device                                │
│ Spotify · Plex · Navidrome · YouTube Music · local players  │
└───────────────────────────┬─────────────────────────────────┘
                            │ submits listens
                            ▼
                    ┌───────────────┐
                    │  ListenBrainz │
                    └───────┬───────┘
                            │ playing-now
                            ▼
                    ┌───────────────┐        ┌──────────────────┐
                    │   BocchiFM    │───────▶│  YouTube Music   │
                    │               │◀───────│   album cover    │
                    └───────┬───────┘        └──────────────────┘
                            │ Rich Presence
                            ▼
                    ┌───────────────┐
                    │    Discord    │
                    └───────────────┘
```

1. `listenbrainz.py` polls ListenBrainz every few seconds for the track playing right now.
2. Track metadata (title, artist, album, duration) is extracted from the response.
3. `album_cover.py` searches YouTube Music for the album, falls back to videos, and builds a high-resolution cover URL.
4. `richpresence.py` updates Discord with the track, artist, album cover and playback timestamps. When nothing is playing, the presence is cleared.

## Features

- Track, artist and album shown on Discord Rich Presence.
- Album art sourced from YouTube Music with high-resolution thumbnails.
- Live elapsed and remaining time based on track duration.
- Activity type set to **Listening** for a native Discord experience.
- System tray menu: **Start**, **Stop**, **Preferences**, **Exit**.
- Automatic presence cleanup when playback stops.
- Error logging to `scrobbling_errors.log` for easy troubleshooting.
- Legacy Last.fm module kept for reference, without affecting the default flow.

## Project Structure

```text
FMStatus/
├── src/
│   ├── main.py                  # Application entry point
│   ├── assets/                  # Icons, logo and images
│   └── core/
│       ├── tray.py              # System tray menu and app lifecycle
│       ├── richpresence.py      # Discord Rich Presence updater
│       ├── listenbrainz.py      # Fetches the currently playing track
│       ├── album_cover.py       # Fetches album covers from YouTube Music
│       ├── config.py            # Reads pref.bcc and Discord client ID
│       ├── cid.py               # Discord application ID
│       ├── preferences.py       # Preference persistence
│       ├── preferences_scr.py   # Preferences window
│       └── lastfm.py            # Legacy Last.fm integration (unused)
├── pref.bcc                     # Local configuration
├── requirements.txt
├── build.bat                    # Builds a single executable with PyInstaller
├── BocchiFM.bat
└── run.vbs
```

## Requirements

- Python 3.10 or newer
- A Discord application ID for Rich Presence
- A ListenBrainz account with a **public** profile

Install the dependencies:

```bash
pip install -r requirements.txt
pip install pystray Pillow ytmusicapi
```

`pystray`, `Pillow` and `ytmusicapi` are used by the tray icon and the YouTube Music cover lookup.

## Configuration

Create a `pref.bcc` file in the project root:

```ini
[user]
u = your_listenbrainz_username
k = unused
```

- `u`: your **ListenBrainz username** — the only value needed to find what is playing.
- `k`: legacy Last.fm API key field. It is no longer used because the Last.fm API key is now paid, but the line is kept so the existing configuration code continues to work.

The Discord application ID is defined in `src/core/cid.py`.

## Usage

From the project root:

```bash
python src/main.py
```

The application starts in the system tray:

- **Start** — begins updating your Discord Rich Presence.
- **Stop** — stops updates and clears the presence.
- **Preferences** — opens the configuration window.
- **Exit** — closes the application.

> Run the app from the project root so that `pref.bcc` and the `src/assets` paths resolve correctly.

## Building a Standalone Executable

```bash
build.bat
```

The executable is generated in `dist/`. Keep `pref.bcc` next to the executable when distributing it.

## Troubleshooting

**Discord is not showing anything**
- Make sure Discord is running before starting BocchiFM.
- Check that the Discord application ID in `src/core/cid.py` is valid.
- Use **Start** in the tray menu.

**Nothing is playing / presence is cleared**
- Confirm your ListenBrainz profile is public.
- Make sure your player is actually submitting listens (or `playing_now`) to ListenBrainz.
- Some players only submit finished listens, not a live "playing now" state.

**Album cover is missing or wrong**
- YouTube Music search may not find obscure, regional or unreleased albums.
- Text-based matching can occasionally pick the wrong edition of an album.
- Check `scrobbling_errors.log` for request errors.

**Debugging**
- Errors are written to `scrobbling_errors.log`.
- You can test the ListenBrainz module directly with `python -m core.listenbrainz` (run from `src/`).

## Roadmap

- Add fallback cover providers for releases that YouTube Music cannot find.
- Smarter album matching with artist/track validation.
- Cross-platform packaging and launchers.
- Optional presence customization (buttons, small image, privacy modes).
- Multiple ListenBrainz profiles.

## Migration Note

BocchiFM previously used Last.fm for both track information and album art. Because the **Last.fm API key became a paid feature**, the project now uses **ListenBrainz** for track information and **YouTube Music** for album covers.

## Disclaimer

BocchiFM is an independent project and is not affiliated with Discord, ListenBrainz, YouTube Music or Last.fm. All trademarks belong to their respective owners.
