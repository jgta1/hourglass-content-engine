# Credits and licences

## Fonts

Instrument Serif, Hanken Grotesk and IBM Plex Mono are used under the SIL Open Font License 1.1. The licence texts are in `licenses/`. Sources: the `ofl/instrumentserif`, `ofl/hankengrotesk` and `ofl/ibmplexmono` folders at https://github.com/google/fonts. The font files are unmodified.

## Software

GSAP 3.14.2 comes from the locked npm package. Its header, copyright and licence link are kept in `assets/runtime/gsap.min.js` and in each film's copy. See https://gsap.com/standard-license/. It is a dependency, not Hourglass intellectual property. Other npm packages, including the official ElevenLabs CLI (1.8.0) and the YAML parser (2.8.1), and the FFmpeg/FFprobe binaries are installed from the lockfile and keep their own licences. No dependency binaries are stored in this repository.

## Music and sound

Each film's music is credited in its `CAPTIONS.md`, `media-ledger.json` and end card. The catalogue in `runtime/music-candidates.json` lists every track's source, credit, licence and SHA-256 hash; raw catalogue files are downloaded on demand, not redistributed here. Procedural sound effects are generated locally and still need a listening check.

## Images, logos and voices

Each film's sourced images, logos and their usage basis are listed in its `media-ledger.json` and credited on its end card and in `CAPTIONS.md`. Company logos identify the companies discussed and don't imply affiliation. Illustrations and on-screen interfaces are reconstructions drawn in code, not screenshots of real systems.

The narration in the example films is recorded audio. It doesn't include access to the voice model that made it or any ElevenLabs subscription. Check that your own narration plan allows commercial use before publishing.

## Your use

The editable materials in this repository are Hourglass's to use and change. Third-party marks, media, fonts, voices and dependencies keep their own terms.
