# Hourglass Content Engine

Short, true-story videos for Hourglass, made with Claude.

Open this folder in Claude Code, give it a topic (or just say **Start**), and it takes the story from research to a finished vertical video. It finds the evidence, writes the script, plans the shots, records the narration, animates the film, and adds captions, music and sound. You get back a video ready for Instagram, TikTok or LinkedIn, with a cover and a post caption for each platform.

You stay in charge of the parts that need judgement. Claude stops and asks you three times: which story to tell, whether the script and storyboard are right, and whether the finished film is good enough to post. It handles the production steps and pauses if it needs account access or approval to spend.

## Watch the examples first

After cloning, open [OPEN-ME.html](OPEN-ME.html) in your browser. It plays three finished films made with this engine, one for each kind of video Hourglass might make:

| Film | Kind of story | What it shows |
|---|---|---|
| **The scammer was talking to an AI** | Investigation | Why an Australian bank works with AI bots that keep scammers talking |
| **AI Open Sauce** | Product launch | What an AI skill is, and a set of them given away for free |
| **Search box to builders in 7 weeks** | Client story | How a company's staff went from using AI as a search box to building their own tools |

Each film lives in its own folder under `projects/` with everything it was made from: the script, sources, narration, animation, music and sound, a music-free version for adding platform audio, covers in two sizes and the post captions. They're fully editable, and they make good starting points for learning how the engine works.

## What you need

- [Claude Code](https://claude.com/claude-code)
- Node.js 22 or newer, and Python 3.9 or newer
- An internet connection the first time, while Claude installs the tools
- For new narration: an [ElevenLabs](https://elevenlabs.io) account (see [Narration](#narration) below)

Setup has been tested on Macs with Apple silicon.

## Get started

1. Clone this repository.
2. Open the folder in Claude Code.
3. Say **Start**.

The first time, Claude spends a few minutes installing what it needs. Then it suggests up to three story ideas, each with its sources, and recommends one. Pick one, or give it your own topic or a link instead.

## Things you can say

Plain English works for everything:

- `Start`
- `Make a film about <topic or link>`
- `In the CommBank film, make the music a little quieter`
- `Change the opening of the Cadence film so that ...`
- `Use these brand colours for new films: ...`

There are also four shortcuts. Type `/` in Claude Code to see them:

| Shortcut | What it does |
|---|---|
| `/new-film <topic or link>` | Starts a new film. Leave the topic blank and Claude suggests up to three ideas. |
| `/edit-film <what to change>` | Changes an existing film and renders it again. Picture, caption, music and sound changes reuse the existing narration, so they cost nothing. |
| `/house-style <what to change>` | Changes the rules every future film follows: tone, audience, formats, colours, music. |
| `/post-ready <film>` | Gathers the videos, covers and captions for posting, and lists anything that still needs sorting first. |

## How a film gets made

1. **Pick the story.** Claude researches and proposes ideas with their sources. You choose one, or bring your own.
2. **Approve the direction.** Claude writes the script and storyboard together, and tells you what the narration will cost before spending anything. You approve them or ask for changes.
3. **Review the film.** Claude records the narration, builds the animation, mixes the sound, checks everything and renders the video. You watch it on your phone with the sound on, and either approve it or ask for changes.

Claude never posts, publishes, emails or buys anything. Posting is always yours to do.

## Narration

The example films are narrated by **Hourglass Signal AU 01**, a natural Australian voice. Their recorded narration is included, so you can watch, edit and re-render all three films without any voice account.

For a new film, you can bring a recording or use ElevenLabs to generate narration. The voice was designed in a separate ElevenLabs account and can't be moved between accounts. When you first need narration, Claude opens the official ElevenLabs sign-in so you can connect your own account, and it never asks for a password or key in the chat. Then you choose one of these:

- **Clone the house voice** from the included recording into your own account. ElevenLabs needs to confirm this is allowed, and you listen to a short test before using it. [How it works](docs/VOICE-CLONE.md)
- **Rebuild a similar voice** from its saved design recipe. [How it works](docs/VOICE-RECREATE.md)
- **Bring your own narration**, from a person or another voice tool. Claude lines the film up to the recording. [How it works](docs/PROVIDERS.md#bring-your-own-narration)

Before any paid narration, Claude shows the estimated credit use and checks your remaining allowance and waits for your go-ahead. A typical film uses about 1,300 to 1,400 characters. The [setup guide](docs/SETUP.md) has the details.

## Make it your own

This is your copy. Every film, rule, colour and script is a plain file you can change, and git keeps the history so nothing is lost. The easiest way to change something is to ask Claude in plain words, check the result, then commit it.

| To change | Look in |
|---|---|
| An example film | `projects/<film>/`, which is generated by `tools/showcase-builders/` |
| A cover | Ask `/edit-film`, or see the [cover command](docs/SETUP.md#covers) |
| How stories are chosen and written | `engine/references/editorial-system.md` and `story-clarity-system.md` |
| Pacing, shots and on-screen text | `engine/references/directing-rhythm-system.md` and `visual-motion-qa.md` |
| Music and sound | `engine/references/audio-music-system.md` |
| Brand colours and safe zones for new films | `config.example.json`, copied to `config.json` |
| The shortcuts | `.claude/skills/` (shortcuts you add there show up in Claude Code too) |
| What Claude does at each step | `CLAUDE.md` |

## Good to know

- **Checks aren't taste.** The automatic checks catch technical problems like timing, layout, sound levels and text in the platform's safe zones. Only a person can tell whether a film is good, so always watch it at phone size with sound before posting.
- **Cadence.** The client story names a real client. Get Cadence's written okay before posting it.
- **Music credits.** The music-free versions still credit the original score on their end card. If you post a film with platform music instead, ask Claude to remove that line and render again.
- **Keep this repository private.** It includes editable work and third-party media. Sources and credits for each film are in its folder, and in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## What's in the folder

| Folder | What's there |
|---|---|
| `projects/` | The films: animation, narration, timings, sources, covers and captions |
| `engine/` | The method: how to choose, write, direct and check a film |
| `.claude/skills/` | The four shortcuts |
| `scripts/`, `runtime/`, `assets/` | The tools Claude runs, the rendering setup, fonts and sounds |
| `tools/showcase-builders/` | The scripts that generate the three example films |
| `docs/` | Setup, narration and cost details |
| `tests/` | Automatic checks for the tools |
