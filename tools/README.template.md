# Free Phonk Library

{{TOTAL}} phonk tracks you can use in videos for free, with the licence noted for each one.

- **{{HOSTED_N}} tracks are in this repo**, ready to download.
- **{{LINKED_N}} more are linked**, because their source sites hand out the files themselves.
- Ready-made credits for every track are in [CREDITS.md](CREDITS.md).
- Another {{RESTRICTED_N}} releases with stricter licences are in [restricted.csv](restricted.csv). **Don't use those in monetised videos.**

This isn't every free phonk track in the world. Nobody has that list, and new tracks appear daily. It covers what could be found and checked by 23 December 2026.

**Jump to:** [In this repo](#tracks-in-this-repo) · [Free Music Archive](#linked-free-music-archive-{{FMA_N}}) · [Wikimedia Commons](#linked-wikimedia-commons-{{COMMONS_N}}) · [free-stock-music](#linked-free-stock-musiccom-{{FSM_N}}) · [NCS](#linked-ncs-{{NCS_N}}) · [Free To Use](#linked-free-to-use-{{FTU_N}}) · [More places](#more-places-to-look)

## Which licence means what

| Licence | Monetised videos | Edit, slow or remix | Credit |
|---|---|---|---|
| CC0 | Yes | Yes | Not needed |
| CC BY | Yes | Yes | **Required** |
| CC BY-SA | Yes, but the video should carry the same licence | Yes, same licence | **Required** |
| NCS | Yes, on your own channel | Only cutting to fit | **Required** |
| Free To Use | Yes, if the credit is there before you publish | Check their licence | **Required** |

NCS and Free To Use are not open licences. Ads, sponsored videos, games and company work may need a paid licence, and you can't re-upload the files.

## Tracks in this repo

Open a track, then press the download button. The files are unchanged from the source. Some have vocals and explicit lyrics or titles. Yiokki's tracks are tagged both trap and phonk.

{{HOSTED}}

## Linked: Free Music Archive ({{FMA_N}})

You need a free account there to download. The CC0 ones need no credit at all.

{{FMA}}

## Linked: Wikimedia Commons ({{COMMONS_N}})

No account needed. Commons volunteers haven't reviewed the licences on most of these yet, so check the source link on the page before a big project.

{{COMMONS}}

## Linked: Freesound ({{FREESOUND_N}})

You need a free account to download. Search "phonk" there for many more loops and drum sounds.

{{FREESOUND}}

## Linked: free-stock-music.com ({{FSM_N}})

No account needed. The tracks carry Creative Commons licences, but the site asks people not to re-upload them to music libraries, so they are linked here and not copied. BPM and mood come from the site.

{{FSM}}

## Linked: NCS ({{NCS_N}})

The best-known tracks here. Put the credit in the description of long videos. On YouTube Shorts, tag **@nocopyrightsounds** and add **#ncs**. NCS lists 76 phonk tracks, and these are the ones that could be read from its public pages.

{{NCS}}

## Linked: Free To Use ({{FTU_N}})

Free in your own videos with the credit. Add it before the video goes public.

{{FTU}}

## Before you upload to YouTube

- Paste the credit. Without it, the licence no longer covers you.
- If you slow, speed up or remix a CC track, add "(edited)" to the credit.
- A claim can still happen, because some artists also sell their tracks through distributors that use Content ID. Dispute it with the track's page and licence.
- Screenshot the licence page on the day you use a track. Pages change.
- Don't release these tracks as your own songs or register them with Content ID.

## More places to look

These have far more phonk, but their terms don't allow copying the files into a library like this.

- [Pixabay](https://pixabay.com/music/search/phonk/): the biggest pile, with thousands of results. Credit is optional.
- [Uppbeat](https://uppbeat.io/music/category/phonk): 124 phonk tracks. Check what the free plan covers.
- [Tunetank](https://tunetank.com/discover/genres/phonk/): free downloads. Check the terms for your platform.
- [itch.io](https://itch.io/game-assets/tag-phonk): game music packs, each with its own licence.

## Left out on purpose

- **Famous songs tagged "public domain" on archive.org.** Anyone can pick that tag when uploading. It doesn't make a Kordhell track free.
- **Uploads by fans or archivists.** Only the artist can give a track away.
- **Rap over someone else's beat,** unless the uploader made the beat too.
- **AI-generated tracks tagged CC0.** Whether the uploader could give them away depends on their plan with the generator.

## Adding a track

Put the mp3 in `tracks/`, add an entry to `catalog.json`, then run `python3 tools/build.py`. It checks the licence, credit and file, and rebuilds this page.

## Licences

Each track belongs to its artist and keeps its own licence, listed above and in `catalog.json`. Nothing here is legal advice. If you own a track and want it removed, open an issue.
