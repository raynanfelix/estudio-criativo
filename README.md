[Português (Brasil)](README.pt-BR.md) · [English](README.md) · [Español](README.es.md)

![Estúdio Criativo](docs/cover.svg)

# Estúdio Criativo 3.1

Write a script from an offer, adapt a video sales letter (VSL) to a new audience or edit footage to the voice. Choose the deliverable, from a clean narration script to a finished video.

**16 styles · 3 production modes · 17 Python tools · 10 sound effects**

[▶ Watch all five videos](https://raynanfelix.github.io/estudio-criativo/) · [Download ZIP](https://github.com/raynanfelix/estudio-criativo/releases/latest/download/estudio-criativo.zip) · [Release notes](https://github.com/raynanfelix/estudio-criativo/releases/latest)

## Install and update

With Node.js, npm and Git installed, run this from your project and select your agent and scope when prompted.

```sh
npx skills add raynanfelix/estudio-criativo
```

**Already installed? Update just this skill.**

```sh
npx skills update estudio-criativo
```

Choose the matching scope or specify one below. After updating, start a fresh session.

| Scope | Update | Remove |
| --- | --- | --- |
| Project | `npx skills update estudio-criativo -p` | `npx skills remove estudio-criativo` |
| Global | `npx skills update estudio-criativo -g` | `npx skills remove estudio-criativo -g` |

**ChatGPT / ZIP** · Where [skill uploads](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) are available, import the latest ZIP through Skills. To update a manual install, back up personal styles and replace the previous package. Keep `estudio-criativo/SKILL.md` intact. A local CLI install does not update cloud copies.

## Scripts for ads, Reels and organic posts

Start with `$estudio-criativo` in Codex or `/estudio-criativo` in Claude Code. Share a product page, audience, country, language, duration and desired action. For writing alone, no video software or paid voice is required.

The agent checks alternatives, buyer questions and complaints in the target market. Findings shape the opening, demonstration and objections. If browsing or evidence is missing, it labels assumptions. Expect a clean read, timed shot list and source notes unless you request copy only.

> Write a 30-second ad for my baking class. Compare three hooks, pick one and show how to calculate portions. Then make a 45-second educational Reel that teaches the method before inviting viewers to the class. Scripts only.

## VSL · Research, writing and editing

The included [VSL map](skills/estudio-criativo/references/vsl.md) covers 22:54 of narration and separates a 13:35 silent end card. The original video and private transcript stay out of the download. The map describes editing decisions and persuasion hypotheses. Conversion data is unavailable.

1. **Analyze.** Supply a new VSL for a full private transcript and a timestamped map of audience, pain, mechanism, proof, objections, offer and CTA. Otherwise use the included map.
2. **Adapt.** Preserve the job of each beat. Replace claims, evidence and scenes with material relevant to the new buyer. Time the full script by chapter, allowing for pauses and demonstrations.
3. **Edit.** Cut dialogue first. Shorten distracting breaths, preserve emotional pauses, carry the voice over B-roll and return on a reaction. Check captions, audio, framing and the final CTA.

**From weight loss to baking.** A familiar object opens a question. Ten boxes need six sweets each. With 810 g of mixture at 15 g each, you fill nine. Show the scale, then the calculation, then the lesson that solves the problem. No health claims or borrowed testimonials.

> Adapt the reference to a five-minute 16:9 VSL for my baking course. Research home bakers in Brazil, cite sources, show the first demonstration within a minute and deliver a complete narration and shot plan. Do not render yet.

[PT-BR · Roteiro](skills/estudio-criativo/references/roteiro.md) · [PT-BR · VSL](skills/estudio-criativo/references/vsl.md) · [PT-BR · Edição](skills/estudio-criativo/references/fala.md)

## Fast · Studio · Cinema

[![Fast / Studio / Cinema](docs/demos/modes.gif)](https://raynanfelix.github.io/estudio-criativo/#compare)

[Fast](https://raynanfelix.github.io/estudio-criativo/#fast) · [Studio](https://raynanfelix.github.io/estudio-criativo/#studio) · [Cinema](https://raynanfelix.github.io/estudio-criativo/#cinema)

Compare the same eight-second voiceover. Fast highlights key words, Studio follows a bakery order and Cinema uses lighting, camera movement and 3D. The agent asks about style, extra footage and restrictions. Choose a mode independently of the format.

### UGC · [▶ 58 s](https://raynanfelix.github.io/estudio-criativo/#creator)

[![UGC](docs/demos/creator.gif)](https://raynanfelix.github.io/estudio-criativo/#creator)

> Edit my Reel using only the attached footage. Keep my voice. Reveal the app when I mention it and return to my face for the question. Deliver MP4, SRT and editable files.

### Motion design

| Social | Studio | Cinema |
| --- | --- | --- |
| ![Social](docs/demos/social.gif) | ![Studio](docs/demos/studio.gif) | ![Cinema](docs/demos/cinema.gif) |

> Create a 20-second vertical ad from this page and narration. Study the reference rhythm, then build original scenes using authorized product screenshots and illustrations.

### Motion graphics from a declarative plan (new in 3.1)

Every edit ships with motion-design finish. Shot planning follows the [visual grammar](skills/estudio-criativo/references/visual-grammar.md) in 1.5–2.5 s windows, choosing among 5 combinable archetypes. The plan becomes a declarative `timeline_plan.json` with layered backgrounds (grid, gobo, radial), kinetic text with outer glow, Figma-style selection boxes, animated counters, floating cards, cursor callouts, CRT/halftone/duotone/grain filters and whip, flash, black-beat and light-leak transitions, with sound effects landing on the entry frame. Rendering runs through `scripts/primitives.py`; delivery requires a contact sheet and visual audit before the final MP4. Shipping captions alone is forbidden.

> Break this voiceover into 2-second windows, pick archetypes from the speech, generate the declarative plan and render with a contact sheet for me to audit before the final MP4.


### [16 styles](skills/estudio-criativo/references/estilos.md)

| ID | Direction |
| --- | --- |
| M1–M3 | Contrast collage, staged archive, illustrated explanation |
| M4–M6 | Musical 3D, product in action, 2D collage |
| U1–U2 | Narrated case, graphic essay |
| H1 | Presenter and continuous line |
| I1–I5 | News, interrupted routine, conversation, direct address, personal story |
| V1 | VSL by chapter |
| E1 | Editorial argument — presenter who proves every line on screen |

## Local production

<details>
<summary>Python 3.11+ · FFmpeg · OpenGL · ElevenLabs</summary>

Rendering depends on the host and installed tools. Use FFmpeg with libass, libx264 and AAC. Run from the skill folder.

```sh
git clone https://github.com/raynanfelix/estudio-criativo.git
cd estudio-criativo/skills/estudio-criativo
python -m venv .venv
```

macOS / Linux · `source .venv/bin/activate`
PowerShell · `.\.venv\Scripts\Activate.ps1`

```sh
python -m pip install numpy pillow opencv-python-headless imageio-ffmpeg
```

Optional transcription and OpenGL 3.3 packages, respectively

```sh
python -m pip install faster-whisper av
python -m pip install moderngl
```

```sh
python scripts/quadros.py clip.mp4 analysis
python scripts/transcrever.py clip.mp4 analysis --modelo small --idioma en
python scripts/legendas.py analysis/clip.mp4.json captions.srt
python scripts/prancha.py clip.mp4 review.jpg 0:0.5:1.2 1.2:2:3
```

Use a constant frame rate clip of at least three seconds for the last example. Check names and prices manually.

| [scripts/](skills/estudio-criativo/scripts) | Tools |
| --- | --- |
| storyboard.py · inspecionar.py | HTML storyboard and technical review |
| frames.py · auditar.py | Frame strips and timing checks |
| montar.py · motion.py | [Timeline](skills/estudio-criativo/references/producao.md) · [Animatic](skills/estudio-criativo/assets/cena.json) |
| primitives.py | Motion-graphics engine: declarative plan, visual primitives and transitions |
| ugc.py · salvar_estilo.py | Fast ad pacing only · Save private styles outside the repository |
| voz.py | ElevenLabs · `ELEVENLABS_API_KEY` |

Use authorized media. Keep keys in the environment. Voice synthesis with `--gerar` sends the script to the provider and may cost money. Check consent, license and budget first.

[Manrope · OFL](skills/estudio-criativo/assets/tempo/OFL.txt) · [Assets](skills/estudio-criativo/assets/tempo/origem.txt)

</details>

[Report an issue](https://github.com/raynanfelix/estudio-criativo/issues) with your agent, OS, skill version and steps to reproduce. Remove credentials and private files.
