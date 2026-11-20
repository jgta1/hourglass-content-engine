# Audio and music system

## Hierarchy

1. Narration carries causality.
2. Music carries continuous tone and forward pressure.
3. Sound effects clarify selected visible actions.

If a cue competes with a word, remove or move the cue before adding more processing. Captions, passive drift and the progress indicator remain silent.

## Narration

- Target calm Australian or restrained British-Australian documentary delivery.
- Prefer a consented real cofounder/narrator voice or a licensed premium synthetic voice that passes a blind human-likeness test.
- Local or free voices are audition candidates, not automatic production defaults.
- Select and accept the house voice once. Reuse that voice and delivery settings; reopen auditions only for a demonstrated performance failure. Approve natural phrasing, breath, consonants and pause logic when establishing or replacing the voice.
- Direct the performance as a smart person telling one surprising thing to a friend, not as an announcer reading a documentary trailer.
- Build forward pressure with writing and performance before processing: compact the first eight seconds, relax non-essential pauses and vary sentence length. Review roughly 150–160 words per minute at the opening, 145–155 in the body and 125–140 at the landing.
- Do not globally accelerate a take to fix an unengaging read. Regenerate at the intended pace first. A 1.03–1.08 speed adjustment is acceptable only after a blind check confirms that breaths, consonants and phrasing remain human.
- Keep the dry narration, word timings and consent/licence record as frozen assets.

## Score

The score runs continuously and evolves across the narrative. The bundled procedural score is demonstration material, not an automatically accepted production soundtrack. Do not extend it and call the result a story-specific score. It may be original, platform-cleared, separately licensed or omitted, as selected in the brief.

Spot three to five sync points before composing: frame-one hook, story turn, optional stop, strongest proof or reveal, and final mark. The score and picture share one energy curve. Do not write a static bed first and scatter effects across it afterward.

For an original prestige-technology score, describe attributes rather than imitating a named soundtrack: prepared-piano or dry mallet pulse, low chamber tension, investigative minimalism, restrained harmonic lift, sparse speech band and no copied melody or motif.

Always export:

- a fully mixed original-score master;
- a musicless master with narration and SFX;
- separate voice, SFX and score stems;
- a cue sheet with safe trim points, story beats and target music level.

Keep one continuous bed at one placed gain. A track's own dynamics can still make it vanish under the opening and crowd the voice at its climax, and splitting the bed into louder and quieter sections to compensate produced audible drop-outs and steps (owner review, 16 Nov 2026). Instead, run `npm run music:even -- SOURCE.mp3 projects/SLUG/assets/audio/music/NAME-even.mp3`, which writes a level-evened derivative using ffmpeg dynaudnorm over a roughly 7 s window. Then set the bed gain so `production:audit --mix` shows every window about 13–16 dB under the voice. The owner heard evened beds at 10–14 dB under as "a little bit too loud" for a journalism and a client story (19 Nov 2026), and earlier could not hear un-evened scores that fell 15–21 dB under. Evening is what makes the narrower middle band work; a promotional film with a deliberate drive may sit nearer 12 dB. Register the derivative with the source credit and the filter settings; CC-BY permits adaptation, but check other licences. If a climax still crowds the voice, a slow ease inside the derivative is preferable to a second audio node. The contract warns on `music_bed_gap` and `music_level_step`.

## Recognisable music

Use a known recording only when one of these is true:

1. it is selected from the destination platform's commercial or licensed library and cleared for the actual Hourglass account, region and use; or
2. Hourglass supplies documented sync and master-use permission.

Do not bundle an unlicensed film or television soundtrack. Do not assume a song visible to a personal account is cleared for business content. LinkedIn has no equivalent posting-time commercial music library in this workflow, so use the original or separately licensed master there.

## Sound effects

There is no cue-count target. Use sound only for a visible material action or an earned editorial turn; silence is valid for most animation. Use no more than one short phrase for each earned editorial action: origin, failure, echo, resolution, evidence, number or final landing. A phrase may contain several tightly related micro-events, such as three reflected-surface contacts and four decreasing arrivals.

Synchronise micro-Foley precisely to visible cause and effect: a line begins drawing, a packet reaches a labelled endpoint, a number finishes settling, a proof stamp lands or a document locks into place. Sounds should describe material and motion—dry graphite, paper friction, restrained relay contact, soft magnetic pulse—not announce that “an animation happened.”

Prioritise landings over entrances. One satisfying cue on the explanatory outcome is usually stronger than several quiet sounds on every moving part.

Generated video audio is not automatically accepted with the picture. Mute it by default. Keep only a story-relevant environmental detail after checking that it is clean, licensable, continuous with the score and quieter than narration; otherwise rebuild the moment from controlled SFX and room tone.

Avoid generic social whooshes, bright stock chimes, permanent hiss, repeating sub-bass and identical clicks for unrelated actions. Review on headphones and an ordinary phone speaker.

### Choosing music for each new film

The catalogue in `runtime/music-candidates.json` is a starting shelf, not the limit. Each film's music is chosen against written criteria, comparing several candidates. Choose it in the story-direction review alongside the script; it isn't a separate approval.

1. **Write the criteria first** in `music_decision.criteria` (`music-cue-sheet.json`):
   - **story emotion:** what the viewer should feel, beat by beat;
   - **energy arc:** where it should be quiet, where it should build, and where it drops out;
   - **genre and texture:** for example, sparse piano over a dark electronic pulse;
   - **reference tracks:** what it should feel like, such as *The Social Network* for investigative tech;
   - **recognisability:** low, medium or high;
   - **must avoid.**
2. **Compare at least two or three candidates** in `music_decision.candidates_considered`, each with `track_id` (or `reference`), `route` and a one-line `verdict` against the criteria. Look beyond the catalogue: search composers' CC-BY or CC0 libraries for music matching the criteria. Check the track page's licence: it must allow commercial use in social video, so no NonCommercial or NoDerivatives licences. The contract warns when criteria are missing or fewer than two candidates were compared.
3. **Add a new track with** `npm run music:register -- --id ID --title "…" --artist "…" --url AUDIO_URL --source TRACK_PAGE --license CC-BY-4.0 --credit "…" --mood MOOD --fit "why it fits"`. It downloads the track once, checks it's audio, hashes it, caches it and adds it to the catalogue. From then on, `npm run music:fetch -- ID` verifies it for any film. Registration records the operator's licence reading; it doesn't certify it.
4. **When recognisability matters** (a trend sound, or a famous score like *The Social Network*), plan it as `music_decision.platform_sound`:
   - **reference:** the sound to look for;
   - **search terms;**
   - **placement:** where it starts and how loud under the voice.

   The film is then posted from `renders/musicless.mp4`, with the sound added in the Instagram or TikTok editor from the library available to the Hourglass business account. The account's commercial library may not include a given song; if it doesn't, use the closest cleared alternative there. A person selects and posts it, and LinkedIn always uses the licensed master. Still choose a licensed `fallback_master_track_id` so `original-score.mp4` stands on its own.
5. **Set where the track starts** (`track_offset_sec`) so its arc fits the story, and set the levels by the audibility rule below. Vary from recent films: the contract warns on reuse without a reason.

The agent can't hear the music: every choice is a hypothesis until the owner listens.

### Investigative and tech-audience scoring

For journalism and investigative films aimed at a tech-literate audience, the owner's reference is *The Social Network* score: sparse piano and strings over dark, pulsing electronics. The aim is mystery and technology, not drama for its own sake.

- **That score can't be bundled.** There's no sync or master licence for it. If Hourglass wants it, it may only be added at posting time from the platform's licensed library for the business account, using the musicless render.
- **For the original-score master,** choose the closest licensed match. The catalogue now includes `nightfall` (piano and strings over rhythmic electronic synths) and `intervention` (dark thriller piano) alongside `machina` and `resonance`.
- **Start where the music suits the story arc,** not at 0:00. Use a track offset, so the open sits in the mystery and the build lands at the story's turn.

**Audibility:** the owner couldn't hear scores sitting 15–21 dB under the narration on a phone. Target about 10–13 dB under the voice through narrated passages.
- Use per-section levels within one track: a little higher under a quiet intro, lower under a crescendo that meets the spoken close, crossfaded over a short overlap.
- `production:audit --mix` now flags music more than 15 dB under speech as possibly inaudible, and music within 10 dB as possibly competing.

### Animation sound: quiet, material, intentional

Films with only a handful of cues feel under-designed. The house default is now a small layer of quiet micro-sounds on the actions that carry meaning: a card or label arriving, a stamp, a highlight or strike, a number settling, an object travelling between two places, items landing in sequence, a reveal that changes the picture. Decorative motion and camera drift stay silent.

- **Level:** these sit well under the voice, roughly −28 to −22 dBFS source peak, and drama hits stay rarer and lower than the narration.
- **Variety:** each action's sound describes its material and motion. Use `soft_pop` for arrivals, `air_pass` for travel, `tick_run` for sequences, `paper_slide`/`paper_peel` for documents, `highlighter`/`graphite` for marks, `rubber_stamp` for stamps and `counter` for figures.
- **Repetition:** don't reuse one click for unrelated actions.
- **Coverage:** `npm run production:audit -- projects/SLUG --mix` reports the share of sync-map actions that carry a cue and warns below 40 %. That's a prompt to look, not a quota. Leave an action silent when sound would distract from the line being spoken.
- **Masking:** a cue the audit flags as masked by speech is raised as a new versioned file or moved to a pause; it isn't left inaudible.

## Platform references

- Instagram licensed library and Sound Collection: https://www.facebook.com/help/instagram/402084904469945
- TikTok commercial use of music: https://support.tiktok.com/en/business-and-creator/creator-and-business-accounts/commercial-use-of-music-on-tiktok
- TikTok Commercial Music Library: https://ads.tiktok.com/resources/help/article/how-to-use-the-commercial-music-library
- LinkedIn copyright policy: https://www.linkedin.com/help/linkedin/answer/a1376070/linkedin-s-copyright-policy

## Production selection and listening evidence

Choose music for the story before polishing animation. Prefer a small, actually approved house catalogue over composing a simple oscillator bed anew for each film. runtime/music-candidates.json lists optional professional tracks with official source/credit requirements, not approved house defaults. New project scaffolds start with an empty audio directory, so reference assets are not inherited as production choices. The operator may acquire a candidate with `npm run music:fetch -- signal` or `resonance`; the helper verifies its frozen hash, caches it outside the release and returns the required credit. Keep external raw music out of the reusable ZIP; acquire verified files locally only when needed. Original generated music remains an optional, separately budgeted route. A reused library cue still needs fitting musical entry/exit and sync points, not an arbitrary self-crossfade to reach runtime.

Attach one short mixed sample to the existing story/preview review when the sonic direction is unproved. Compare music options under the same narration at comparable levels, so louder is not mistaken for better. Record accepted track/version, trim, license/credits and reference sample with its approval scope. Reuse the quality reference and selection method in later videos; choose their music and effects from each story. An accepted excerpt does not approve every use of that track or the final film mix. Include new choices in the normal story-direction/preview reviews, without adding a separate music approval for every post.

For each SFX, record the visible action ID, material, onset, duration and landing. A drawn path may use a short texture that ends with the path; a count can use a restrained settling cue; a stamp contact gets one dry impact. A sound starting on a cue word does not prove it fits the animation. Reusing one file is appropriate only for the same physical action/material; a dollar figure, email and document should not inherit one generic stamp sound merely because all arrive.

Run production:audit with --mix to obtain the actual opening, placed-track details and three short listening excerpts. It reproduces simple static-gain mixes and refuses unsupported effects/automation; use the renderer offline mix for those. With --mix it also reports `mix_diagnostics`: per-window music level under active speech (flagged above 24 dB below the voice as likely inaudible, or within 10 dB as likely competing) and each effect's peak against the speech under it (flagged more than 6 dB under as likely masked). In the pilot-3 audit these flags matched the three effects the operator had to raise by hand. Its file-wide RMS/peak figures are diagnostics, not perceived quality or proof of a premium mix. In the Air Canada run the placed score measured about 24.5dB below the narration by file-wide RMS, illustrating why a gain of 0.2 alone was not sufficient evidence. Do not automatically raise every later score by that amount.

Present actual audio for human normal-speed listening. If the agent cannot hear it, say so and keep voice/music/SFX acceptance pending. New production music/effects still require the normal finished-preview listening acceptance; prose such as “subtle”, a clean peak report, and synced timestamps cannot manufacture that proof.


## Variety with a consistent Hourglass identity

The owner selected comparison A (“Signal to Noise”, no-piano-melody mix) as the preferred direction for the Air Canada film. The actual approved excerpt and credits travel in assets/audio-references/; use it for listening comparison, not as a production bed. Treat that excerpt as a quality reference for restrained cinematic tension and space around speech. It is not a default soundtrack for all stories, approval of a full-length mix, or approval of the comparison's absent SFX.

Before storyboarding, fill the music_decision in music-cue-sheet.json: the story's emotional job, musical character, selected track or sourcing direction, and why it fits. Possible directions include investigative chamber tension, precise electronic motion, curious/warmer discovery, or sparse documentary atmosphere. Choose the direction from the incident; do not force every topic to feel ominous.

Look at the most recent available projects' cue sheets. Vary both track selection and the musical language when the story calls for it. Deliberate series continuity can reuse a track with an explicit reason; arbitrary rotation or random pitch changes are not creative variety. The starter catalogue is extensible and is not the complete music library. Source and record additional suitable music, or use an already-authorised generation route with source/cost records; the two starter tracks are not the only permitted choices. Keep an unresolved music choice visible instead of silently falling back to the demo bed or a purchase.

For sound design, choose materials and actions first, then assets. Examples:
- A fine path can have a short dry graphite or soft friction body, ending exactly when the draw stops.
- A document can slide with paper movement and one restrained contact/settle; a folder need not sound like an electronic packet.
- A signal can have a small muted transmission/arrival detail, timed to the receiver rather than a generic whoosh.
- A counter can use a brief tactile acceleration and a final settle; avoid a separate loud tick per digit.
- A latch, button or control can have one precise contact and short release. Captions, cosmetic drift and progress bars remain silent.

These are options, not a checklist to put in every video. An intricately designed gesture may contain initiation, movement texture and landing as a single restrained phrase; use only the layers that explain the visible action. Choose duration, attack, density, gain and spatial placement deliberately. Variation follows material, distance, force and story function. Preserve a sound identity for the same recurring object within a film, and change material families between stories when their worlds differ.

For each placed effect, record its visible_action_id, material, sync_point (onset, movement or landing), start and duration, plus a reason. Keep continuous drawing textures bounded to the visible motion and audible below speech. Do not distribute sounds to fill silence or make every moving element audible. Check picture-plus-sound in motion, then speech intelligibility on a phone speaker; check subtle detail on headphones. A “premium” adjective, asset count or timing report cannot replace that listening judgment.

## Executable production contract (new projects)

runtime/music-cue-sheet.template.json is the canonical cue format. Before narration, fill the story emotion, musical character, track/intentional silence, fit reason and recent-project comparison. An empty history is valid only with a history_note explaining that there are no recent projects. Track reuse raises a warning unless its story-specific reason is recorded; reuse is not automatically wrong. Comparison A is a quality reference, not a default track. Catalogue moods are selection hypotheses, not listening acceptance.

For selective procedural micro-Foley, set recipe, integer seed, duration and peak_dbfs on chosen cues and run npm run sfx -- projects/SLUG. Available recipes: paper_slide, paper_peel, paper_settle, rubber_stamp, graphite, pen_ticks, ui_arrive, ui_latch, highlighter, wood_tick, counter. Source peaks from -45 to -12 dBFS are allowed, not recommended targets for every sound. Use different materials/recipes/parameters according to the picture, or source a fitting recorded sound. No quota, no requirement to sonify everything, and no guarantee synthesized sound is premium. The tool does not add audio tags or mix the film automatically: the operator places the chosen cues at their actual timings.

After narration, each cue has id, file, material, visible_action_id, sync_point, start, duration and reason. sync-map.json has events: [{id, description, visual_time_sec}]. The onset/contact named by the cue must correspond to that event, within 0.12 seconds, and placed audio tags must match the cue sheet. Use a separate event for a delayed landing. This enforces declared timing, not semantic truth; watch/listen to verify the drawing really performs that action.

Intentional no-music or no-SFX is valid when explained. The production audit checks the versioned contract, planned/placed effects, paths and timing; the human still judges tone, continuity, intelligibility and sound quality. No paid music-generation service is configured by default.
