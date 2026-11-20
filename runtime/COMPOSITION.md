# Local HyperFrames contract · pinned 0.8.137

Use root wrappers; no global CLI/custom skill is required. `npm run hf -- docs TOPIC` exposes the installed documentation; inspect `data-attributes`, `gsap`, `compositions`, `rendering` or `troubleshooting` as needed. `npm run hf -- catalog --query "PLAIN ENGLISH NEED"` searches for a suitable existing primitive before building a named effect. Do not install upgrades into an accepted project without testing a copy.

The supplied film is a real HTML/SVG/GSAP composition, not a storyboard slideshow. New projects have media/defaults and review scaffolding but no invented story or prefilled film. Author `index.html` after the script and narration establish what must be explained.

## Minimum shape

```html
<!doctype html>
<html><head><script src="./assets/gsap.min.js"></script>
<style>
@font-face{font-family:Hanken;src:url('assets/hourglass-hanken-grotesk-latin.woff2')}
html,body{margin:0;width:100%;height:100%;overflow:hidden}
#root{width:100%;height:100%;position:relative;background:#0A1412;color:#F7F6F2;font-family:Hanken}
.clip{position:absolute;inset:0}
#headline{position:absolute;left:80px;top:180px;width:800px;font-size:64px}
</style></head><body>
<div id="root" data-composition-id="film" data-start="0" data-duration="6" data-width="1080" data-height="1920">
 <div class="clip" data-start="0" data-duration="6"><div id="headline">One clear idea.</div></div>
</div>
<script>
const tl=gsap.timeline({paused:true});
tl.fromTo('#headline',{opacity:0,y:12},{opacity:1,y:0,duration:.3},0);
window.__timelines=window.__timelines||{};
window.__timelines.film=tl;
</script></body></html>
```

This is a technical skeleton, not an acceptable finished creative film. Standalone roots are direct body children, never in a template. Root canvas size comes from the data attributes; root CSS is 100%. One registered paused timeline per composition, matching its composition ID. Finite, deterministic motion; no wall clocks, random calls, render-time network fetches or infinite loops. Initial and future states must work under direct seeking and reverse seeking. Avoid CSS/GSAP transform fights and leaking text before a reveal. Animate visual children, not framework-owned clip visibility.

For modular scenes, use `data-composition-src` and a templated child; keep its styles/scripts inside that template and IDs unique after assembly. Prefer a single file for a short continuous visual world unless modularity has a clear purpose. Use the existing film as runtime reference, not a fixed scene template.

## Media, timing and sound

Local assets only in a frozen release. Every audio node needs a unique ID, `src`, `data-start`, `data-duration`, `data-volume` and meaningful `data-audio-group` (`voiceover`, `music`, `sfx`). Let the framework seek/play it; do not call browser media playback manually or add `crossorigin`. Consult installed docs for effects/automation payloads. The renderer's voice, music and SFX groups allow independent treatment. Root duration must include the ending hold and every intended clip end.

Derive spoken caption timings from provider alignment/local transcription, plus the recorded media start offset. Do not estimate speech timings once audio exists. Keep caption text and the on-screen explanation complementary; remove redundant headline clutter. Exact literal text can be its own caption when intentionally designed. Every key object action has a named spoken cue and a readable arrival/hold. A new script invalidates old cue timing.

Use a continuous restrained score, with space carved under the narrator. Only a few meaningful actions need a tactile cue: an answer arriving, a count landing, a path resolving. A line is not an automatic invitation to add a whoosh. Do not add a humming bass loop or SFX to every word. Listen at normal speed; numerical peak/loudness checks do not certify a premium mix.

## Checks and output

```sh
npm run check -- projects/SLUG
npm run hf -- timeline --json --project projects/SLUG
npm run hf -- snapshot --at 0,3,12 --project projects/SLUG
npm run preview -- projects/SLUG
npm run render -- projects/SLUG
```

Choose actual scene/transition times rather than copying those example snapshot values. Check writes raw and JSON evidence in `qa/`; clear lint/runtime failures before trusting sample counts. It examines bounds, motion and contrast, but semantic connector endpoints, intentional overlaps, narration alignment, face crops and mobile overlays still need visual review. Never suppress real findings merely to get green output.

Render produces 30 fps 1080×1920 MP4s at `renders/original-score.mp4` and `renders/musicless.mp4`. The wrapper creates musicless from a temporary copy with music nodes hidden; it does not change the accepted source. Verify actual duration, audio and dimensions with bundled FFprobe after rendering. The two outputs retain narration and intended SFX. Render only within the user's approval scope. Publishing is separate.

## Frame balance, source rails and text fit

- **Compose on the whole frame.** The top and right guards keep essential text, numbers, faces and logos clear of platform UI; they aren't margins. Centre each set's content on the frame (about 120 px from each side) and let panels and scenery extend into the right guard. Keep essential text within x ≤ 930. Content that hugs the left with an empty strip on the right reads as a mistake. `npm run frames` reports `picture_off_centre` when the left and right margins differ by more than 16 px; full-bleed scenery rows are ignored so they can't hide an off-centre panel. Owner review found 20–40 px offsets visible on a phone.
- **Rails carry sources, not disclaimers.** A short source line belongs where a fact or quote is on screen. Drop "illustration" labels where nothing could be mistaken for a real record. Keep a one-word "reconstruction" note only where a viewer could take the picture for real evidence (a call, a chat, a document). Credits for photos, logos and music go on the end card and in the captions, not under each image.
- **Fit text to its box.** Size every bubble, chip and panel to its text plus padding; never assume a fixed width. `npm run frames` reports `text_overflows_box` when SVG text runs past the panel it sits on.
- **Big figures can build,** but only with a supported claim. A count-up or accumulating picture can give a large, directly sourced figure (`verification: supported` in `claims.json`) the weight it deserves. Mark it with `data-hg-claims`. Attributed estimates and quotes stay statements.
- **Use the real mark** where a named product or company is shown, when its logo can be sourced from an official or reliable source. Record the logo in `media-ledger.json` as editorial identification and note non-affiliation in the credits.

## Bundled house motion helpers

New projects include assets/hourglass-motion.js; load it after GSAP. Example (inside the composition's existing paused timeline):

```js
HG.drawLine(tl, '#connection', {at: cueTime, duration: .65});
HG.counter(tl, '#total', {at: countTime, duration: .8, to: 900});
HG.stamp(tl, '#withdrawn', {at: withdrawalTime});
HG.caption(tl, '#caption-1', {start: wordStart, end: phraseEnd});
HG.wordCaption(tl, '#caption-2', {start: phraseStart, end: phraseEnd, words: [w1Start, w2Start, w3Start]});
```

**Word-synced captions are the house default for narrated films.** Give each spoken word its own `<span data-hg-word>` inside the caption, keeping explicit line wraps as block spans. Pass each word's provider start time (plus the narration placement offset) in `words`. Unspoken words sit dimmed; each word lifts to full brightness on its own start and stays bright, so the eye follows the voice. Keep one caption on screen at a time, two lines at most, with phrase breaks at natural pauses. Use `HG.caption` only for text that is not spoken, such as a quoted on-screen line.

Use explicit real cue values, not the sample variable names. The helpers hide targets before scheduling and reject .clip containers. Draw paths are hidden as well as dashed, preventing round-cap dots before their entrance. Counters start empty. Keep headings/labels in separate boxes with deliberate line heights; do not use these helpers as a layout engine. Motion still needs normal-speed and direct/reverse-seek inspection.

A connector's endpoints must represent a real relationship and both objects must be visible when it arrives. Leave intentional gaps around card borders and labels. Use a finite bounded shape; do not draw through text. No automatic sound is attached: select only actions whose tactile cue aids the explanation.

Frame review now includes before/during/after action samples. For local iteration use npm run frames -- projects/SLUG --from 12 --to 22. Full check/capture fingerprints HTML, timing data and assets and refuses results if inputs change while running. Freeze the candidate first. These checks do not prove story comprehension or premium sound.

## Story world, camera and guard layers (contract 4)

Put the illustrated world in an ordinary (non-clip) `#world` element inside the timed clip, larger than the frame if the story needs it, and mark it `data-hg-layer="scenery"`. Mark essential labels nested in it `data-hg-essential`. Frame it only with `HG.world(tl,'#world',{focus:[x,y],scale})` and `HG.camera(tl,'#world',{at,duration,focus,scale})` (duration 0 is a cut). Separate illustrative sets in one world, joined by object/action match cuts, are valid; a camera move over one static surface is not a change of viewpoint. Write the matching `shots` in visual-story.json first; `npm run shots -- projects/SLUG` samples the built camera in a project-only loopback browser (external requests blocked) and reports any promised framing that was not built. Keep paper and text out of the caption band rather than hiding them under an opaque fade; mark an intentional overlap with `data-layout-allow-occlusion`.

## Figures: statements, not meters (added 2026-11-09)

Use `HG.counter` only for figures whose claim is `verification: "supported"`. Cite the claims on the counter's target (`data-hg-claims="C3"`). Show an attributed figure as a quote from its source (speaker visible, number set as quoted text). Show a disputed pair as two quotes with no tally between them. A dramatised clock or timer in a labelled reconstruction declares itself with `data-hg-illustrative="..."`. `npm run contract -- projects/SLUG preview` warns about unlinked counters and counters on unsupported claims. A counter gets a "settling" sound only when the number is measured.
