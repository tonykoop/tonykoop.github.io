# Maker video index

Edit techniques.json and videos.json, then rebuild from the site root with the Maker instrument-video-curator skill. The live search happens in Claude or Codex. The local renderer only processes source records. The public catalog remains the authority for design names and credited images.

```sh
python makers/update.py /path/to/instrument-video-curator/scripts/feed.py --listings
```

Omit --listings for a watched-only edition. The initial snapshot uses --as-of 2026-12-26 and --listings. All initial links were selected from YouTube titles, channel attribution and available descriptions. None has been watched end to end in this review. The date records listing review. No access to a viewer's social account is needed to build the index.

Match records to the slug, original maker, build step and specific question. Keep creator URLs intact and record actual viewing notes before upgrading to watched. Hold a disputed or removed entry. Revisit older links at least every six months. Re-run after regenerating library.html. Confirm that each card opens the right instrument. Video links go directly to the original platform and never autoplay.

Do not copy private source records into this repository. Reels discovery uses a public search restricted to Instagram reel pages. Shorts search includes the Shorts tag and may also return full-length videos.
