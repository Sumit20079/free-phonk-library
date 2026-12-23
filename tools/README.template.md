# Free Phonk Library

Phonk for videos, games and edits, with every licence checked on the track's own page.

- **{{HOSTED_N}} tracks are in this repo**, ready to download.
- **{{LINKED_N}} more are linked**, because their source sites hand out the files themselves.
- Every track has a ready-made credit in [CREDITS.md](CREDITS.md).

## "Copyright free" is not quite real

Almost all music has an owner. What you want is a licence that lets you use it. This library only takes three:

| Licence | Use in videos, even monetised | Remix or cut | Credit |
|---|---|---|---|
| CC0 | Yes | Yes | Not needed |
| CC BY | Yes | Yes | **Required** |
| CC BY-SA | Yes | Yes, but your version must carry the same licence | **Required** |

Setting a track to video counts as adapting it, so a video using a CC BY-SA track should carry that licence too. If you don't want that, skip those tracks.

## Tracks in this repo

Open a track, then press the download button. The files are unchanged from the source.

{{HOSTED}}

## Linked: Free Music Archive ({{FMA_N}})

You need a free account there to download. The HoliznaCC0 tracks are CC0, so they need no credit at all.

{{FMA}}

## Linked: free-stock-music.com ({{FSM_N}})

No account needed. The tracks carry Creative Commons licences, but the site asks people not to re-upload them to music libraries, so they are linked here and not copied. BPM and mood come from the site.

{{FSM}}

## Before you upload to YouTube

- Paste the credit. Without it, a CC BY licence no longer covers you.
- If you slow, speed up or remix a track, add "(edited)" to the credit.
- A claim can still happen, because some artists also sell their tracks through distributors that use Content ID. Dispute it with the track's page and licence.
- Don't release these tracks as your own songs or register them with Content ID.

## Left out on purpose

- **NCS, Pixabay and similar "no copyright" sites.** Fine for your videos, but not licensed for sharing the files in a library.
- **NoDerivatives (ND) and NonCommercial (NC) tracks.** ND doesn't cover syncing to video, and NC doesn't cover monetised videos.
- **Famous songs tagged "public domain" on archive.org.** Anyone can pick that tag when uploading. It doesn't make a Kordhell track free.
- **Tracks tagged CC0 but made with AI music generators.** Whether the uploader could give them away depends on their plan with the generator.

## Adding a track

Put the mp3 in `tracks/`, add an entry to `catalog.json`, then run `python3 tools/build.py`. It checks the licence, credit and file, and rebuilds this page.

## Licences

Each track belongs to its artist and keeps its own licence, listed above and in `catalog.json`. Nothing here is legal advice. If you own a track and want it removed, open an issue.

Licences were checked on 23 December 2026.
