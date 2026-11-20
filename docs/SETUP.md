# Setup

## What you need

- [Claude Code](https://claude.com/claude-code)
- Node.js 22 or newer, and Python 3.9 or newer
- An internet connection for the first setup, which installs the pinned tools and a local browser used for rendering
- For generated narration through ElevenLabs: an ElevenLabs account

The engine has been tested on Macs with Apple silicon. Other systems have yet to be tested.

## First run

1. Clone the repository.
2. Open the whole folder in Claude Code (the folder with `CLAUDE.md` in it) and trust it when asked.
3. Say **Start**, or give it a topic or a link.

Claude installs everything on the first run, checks your setup, then proposes sourced story ideas. You don't need a long prompt or any extra installs. If a download fails, Claude tells you which one, tries once more, and then stops and explains what's wrong.

## What works straight away

You don't need any accounts to:

- watch, edit and re-render the three example films, because their narration is already recorded
- research, script and storyboard new stories
- build the animation for a new film as a draft

Generate narration through ElevenLabs or [import a recording](PROVIDERS.md#bring-your-own-narration). [VOICE-SETUP.md](VOICE-SETUP.md) explains how to connect one, and the [main read-me](../README.md#narration) explains your narrator options.

## Covers

Every film has a tall cover (`cover.png`, 1080×1920) and a square-ish one for feeds (`cover-4x5.png`, 1080×1350). The easiest way to change one is to ask Claude, or use `/edit-film`. Behind the scenes it uses:

```
npm run cover -- projects/<film> --at 12.5 --headline "Your headline"
```

This takes the frame at 12.5 seconds, hides the captions, adds the headline and crops the 4:5 version to fit. Use `\n` in the headline for a line break.

A cover can also be designed from scratch as a small web page in `projects/<film>/renders/cover/index.html` (the CommBank cover is one). Edit that page, then run:

```
npm run cover -- projects/<film> --designed
```

## What to expect

- The three example films were made with this engine and refined over several rounds of review. Expect your first new film to need a round or two of feedback too.
- The automatic checks cover timing, layout, sound levels and platform safe zones. They can't judge the story, the taste or whether viewers will understand it. That's your job at the three reviews.
- Before any paid narration, Claude shows the cost and waits for your go-ahead. Check that your ElevenLabs plan allows commercial use before you publish.
- Nothing is ever posted, sent or bought for you.
