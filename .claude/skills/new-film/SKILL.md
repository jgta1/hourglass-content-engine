---
name: new-film
description: Make a new Hourglass short film from a topic, a URL, or no topic at all (Claude proposes ideas). Use when someone wants a new video, story ideas, or says Start.
argument-hint: "[topic or URL, or leave blank for ideas]"
---

Make a new film with this repository's workflow. Read `CLAUDE.md` first; it owns the steps, the checks and the rules on spending.

1. If `$ARGUMENTS` names a topic or URL, start research on it. If it is empty, propose up to three sourced story ideas and recommend one.
2. Stop at the three human reviews only: which story, the script and storyboard together (with the narration spend plan), and the finished cut.
3. Do the setup, commands and records yourself. Never ask the person to run commands, fill in JSON or paste a prompt.
4. Spend nothing on narration without an agreed allowance. Never publish, post or send anything.
5. When the person accepts the cut, offer to commit it with a short plain-English message.

To change the format (for example an open-source launch or a client story instead of an investigation), read the relevant parts of `engine/references/editorial-system.md`. Agree the change with the person before the story review.
