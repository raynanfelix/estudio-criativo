<p align="center">
  <img src="docs/cover.svg" width="100%" alt="Estúdio Criativo — Video editing and motion design for AI agents">
</p>

<p align="center">
  <strong>Turn footage, a script or a product brief into a video cut to the voice.</strong><br>
  15 editing styles &nbsp;·&nbsp; 10 original sound effects &nbsp;·&nbsp; 13 Python tools
</p>

<p align="center">
  <a href="#install">Install</a> &nbsp; / &nbsp;
  <a href="https://github.com/raynanfelix/estudio-criativo/releases/latest/download/estudio-criativo.zip">Download ZIP</a> &nbsp; / &nbsp;
  <a href="skills/estudio-criativo/references/estilos.md">Style library</a> &nbsp; / &nbsp;
  <a href="#try-it">Example prompts</a>
</p>

## See the edits

<table>
<tr>
<td width="33%" align="center"><img src="docs/demos/social.gif" width="100%" alt="A baker takes an order, followed by an animated guide, a sales calculation and a phone screen"></td>
<td width="33%" align="center"><img src="docs/demos/studio.gif" width="100%" alt="A green 3D receipt printer feeds a checklist into view before a phone reveals the digital guide"></td>
<td width="33%" align="center"><img src="docs/demos/cinema.gif" width="100%" alt="A luminous clock changes into a red vortex and reveals a banknote"></td>
</tr>
<tr>
<td align="center"><strong>Mixed media</strong><br>Photography, type and 3D</td>
<td align="center"><strong>Product animation</strong><br>Camera, materials and timing</td>
<td align="center"><strong>Cinematic motion</strong><br>Lighting and transitions</td>
</tr>
</table>

The first two edits use the same eight-second narration. One follows a baker's order. The other turns each spoken step into a printed line. The third is a separate study of time and money. These silent excerpts are compressed for GitHub and stay outside the skill ZIP.

### Creator edit · Before and after

<p align="center">
  <img src="docs/demos/creator.gif" width="540" alt="Original talking-head footage alongside an edited Reel with animated emphasis, a profile label and illustrated inbox messages">
</p>

Watch the phrase *personal brand* take the emphasis. When the speaker describes incoming inquiries, the edit cuts to an illustrated inbox. The messages are illustrative, not screenshots. This silent excerpt is shared with permission.

[▶ Watch the full creator edit with audio · 58s](https://raynanfelix.github.io/estudio-criativo/#creator)

### Fast, Studio and Cinema · 2.0

[![Three synchronized edits of the same eight-second narration](docs/demos/modes.gif)](https://raynanfelix.github.io/estudio-criativo/#compare)

[▶ Compare with sound](https://raynanfelix.github.io/estudio-criativo/#compare) · [Fast](https://raynanfelix.github.io/estudio-criativo/#fast) · [Studio](https://raynanfelix.github.io/estudio-criativo/#studio) · [Cinema](https://raynanfelix.github.io/estudio-criativo/#cinema)

Listen to the same eight seconds in three cuts. Fast uses graphic cues, Studio follows a bakery order and Cinema moves from a spinning coin to a 3D calculator. Open each cut to hear its own mix. All three modes ship in [v2.0.0](https://github.com/raynanfelix/estudio-criativo/releases/tag/v2.0.0).

| Mode | Best for | Editing priorities |
| --- | --- | --- |
| Fast | Testing a hook | Clean dialogue, graphic cues and readable timing |
| Studio | A finished creator ad or product demo | Shot planning, relevant B-roll and sound design |
| Cinema | A carefully directed sequence | Camera continuity, lighting, materials and optional 3D |

### How the edit comes together

The agent reviews the full recording and builds a dialogue cut first. It trims false starts, softens distracting breaths and keeps pauses that carry emotion. Captions and graphics follow the revised timing. When a speaker mentions an app, the editor can carry the voice over a screen recording and cut back on the reaction. Transitions earn their place by helping the viewer follow the action.

Try **“Edit this Reel in Studio. Keep my voice, use the attached screen capture when I explain the app and return to my face for the conclusion.”**

[Production modes](skills/estudio-criativo/references/modos.md) · [Dialogue editing](skills/estudio-criativo/references/fala.md) · [Review checklist](skills/estudio-criativo/references/revisao.md)

## Install

Run this in your project folder with [Node.js and npm](https://nodejs.org/) and Git installed.

```sh
npx skills add raynanfelix/estudio-criativo
```

Follow the [Skills CLI](https://github.com/vercel-labs/skills) prompts to choose your agent and project or global scope. In an agent terminal, the CLI may detect your environment and install directly. Start a new session if the skill does not appear.

<details>
<summary><strong>ChatGPT and manual installation</strong></summary>

1. Download [estudio-criativo.zip](https://github.com/raynanfelix/estudio-criativo/releases/latest/download/estudio-criativo.zip) from Releases. Use the skill archive rather than GitHub's repository source archive.
2. In eligible ChatGPT workspaces, open **Skills → Add → Upload from your computer**. Select the downloaded package and follow the review prompts. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for availability and administrator controls.
3. In another compatible app, use its skill importer or unpack the archive into the app's skills directory. Keep the `estudio-criativo/SKILL.md` layout intact.
4. Start a new conversation and ask the agent to use Estúdio Criativo. Installing a CLI skill on your computer does not automatically install it in a cloud workspace.

If the host lacks file execution, video decoding, image generation or audio tools, request a script and an editable production plan. Rendering requires a compatible environment. The source playbooks are primarily in Brazilian Portuguese. You can prompt in English or another language and specify the audience language separately.

</details>

## Try it

In Codex, reference `$estudio-criativo`. In Claude Code, try `/estudio-criativo`. Other clients may expose a skills picker or match the description automatically.

**Edit an existing Reel**

> Use $estudio-criativo to edit my attached 15-second clip for Instagram. Keep my voice. Show the product when I mention it and return to my face for the question. Only use the supplied footage. Deliver an MP4 and an SRT.

**Make an original motion ad**

> Use $estudio-criativo with this product page and voiceover. Show me the available styles. Build a 20-second vertical ad for independent bakers. Use real product screenshots and original illustrations. Make the price readable on a phone.

**Remodel a reference**

> Study the pacing of this reference and create an original explainer on a different topic. Keep the rhythm, change the framing and visual metaphor, and use no footage or audio from the reference.

**Plan a video sales letter**

> Map the hook, audience, mechanism, proof, objections, offer and call to action in this VSL. Adapt the structure to my course in a five-minute 16:9 script. Flag unsupported claims. Deliver only the script and shot plan.

## From brief to final cut

1. **Brief.** Identify the audience, offer, destination, duration, voice and rights. The agent offers a style menu and asks about extra product photos, demonstrations and asset restrictions.
2. **Direction.** Choose a style or combine complementary techniques. Plan aesthetics, movement within the frame, camera perspective and editorial rhythm separately.
3. **Timing.** Use the recorded voice or an approved script. Map visual changes to phrases, gestures and musical accents. Keep product evidence distinct from illustrative material.
4. **Production.** Combine live footage, B-roll, typography, diagrams, compositing or 3D when the brief calls for them. A reference can guide technique without becoming the new video's cast or storyboard.
5. **Review.** Check framing, lip sync, split screens, caption readability, audio levels, transitions and the exported file. The agent flags unresolved limitations before delivery.

For a full production, ask for the video, captions, editable source and asset notes. For a plan or analysis, no voice synthesis or rendering is required.

## Style library

| IDs | Direction |
| --- | --- |
| M1–M3 | Contrast collage, staged archive, illustrated explanation |
| M4–M6 | Musical 3D, action-led product demo, social 2D collage |
| U1–U2 | Narrated case study, graphic essay |
| H1 | Presenter connected to motion through a continuous line |
| I1–I5 | Object-led news, interrupted routine, conversation cut, direct address, personal story |
| V1 | Chapter-based video sales letter |

The [catalog](skills/estudio-criativo/references/estilos.md) contains all 15 profiles with timing notes and adaptation ideas. The original reference videos, private transcripts, user footage and saved personal styles are excluded. The package includes [10 synthesized sound effects](skills/estudio-criativo/assets/sfx) and an optional technical motion study.

## Local production

<details>
<summary><strong>Set up Python, FFmpeg and optional rendering tools</strong></summary>


For planning and writing, the agent can read the Markdown directly. For local video work, clone the repository and use Python 3.11 or later. Run the examples from the skill directory.

```sh
git clone https://github.com/raynanfelix/estudio-criativo.git
cd estudio-criativo/skills/estudio-criativo
python -m venv .venv
```

Activate with `source .venv/bin/activate` on macOS or Linux, or `.\.venv\Scripts\Activate.ps1` in Windows PowerShell. Then install only what you need.

```sh
python -m pip install numpy pillow opencv-python-headless imageio-ffmpeg
# Optional local transcription
python -m pip install faster-whisper av
# Optional OpenGL 3.3 study
python -m pip install moderngl
```

Use a recent FFmpeg build with libass, libx264 and AAC for editing. The helper scripts can fall back to imageio-ffmpeg. The external Remotion project is optional and is not bundled.

### Analyze footage and prepare captions

Replace the input path with your own video. Keep private media and outputs outside the repository. The first transcription run may download model weights.

```sh
python scripts/quadros.py /path/to/clip.mp4 /path/to/analysis
python scripts/transcrever.py /path/to/clip.mp4 /path/to/analysis --modelo small --idioma en
python scripts/legendas.py /path/to/analysis/clip.mp4.json /path/to/captions.srt
python scripts/prancha.py /path/to/clip.mp4 /path/to/review.jpg 0:0.5:1.2 1.2:2:3
```

The last command expects a constant-frame-rate clip at least three seconds long. Each range specifies start, peak and end in seconds. Review the transcript manually, particularly names, prices and claims.

### Other helpers

| File | Purpose |
| --- | --- |
| `scripts/storyboard.py` | Turn a JSON shot plan into an HTML storyboard. |
| `scripts/inspecionar.py` | Check duration, resolution and audio, then flag potential issues for human review. |
| `scripts/frames.py` | Export frame strips for close inspection. Allow disk space for long clips. |
| `scripts/auditar.py` | Flag timing issues in a transcript or voice alignment. |
| `scripts/montar.py` | Render a timeline with cuts, supporting media, captions and sound. See the [timeline format](skills/estudio-criativo/references/producao.md). |
| `scripts/motion.py` | Render a simple animatic. Replace placeholder image and font paths in [cena.json](skills/estudio-criativo/assets/cena.json). |
| `scripts/ugc.py` | Check the optional fast-ad pacing profile. Do not apply this constraint to long-form VSLs. |
| `scripts/salvar_estilo.py` | Save a personal style profile. Use `--pasta` with a private directory outside the repository. |
| `scripts/voz.py` | Optional ElevenLabs narration and word timing. |

### Voice and privacy

Use the original audio when available. For new narration, the agent checks available connectors. The optional ElevenLabs helper reads `ELEVENLABS_API_KEY` from your environment. Never put a key in a prompt, commit or shared archive. Listing voices contacts the provider. Synthesis with `--gerar` sends the script and can incur charges. Check the voice license and budget first.

Only use footage, music, likenesses and product claims you have permission and evidence to use. Review generated assets before publication. The Manrope fonts in the optional study include their [OFL license](skills/estudio-criativo/assets/tempo/OFL.txt) and [asset notes](skills/estudio-criativo/assets/tempo/origem.txt).

</details>

## Maintenance

<details>
<summary><strong>Update or remove the skill</strong></summary>


```sh
npx skills list -g
npx skills update estudio-criativo -g
npx skills remove estudio-criativo -g
```

Omit `-g` for project installs. For manual installs, back up personal files and replace the skill folder with the latest release. If you cannot find the skill, confirm the installation scope, restart the agent and check whether your workspace allows custom skills.

</details>

## Feedback

[Open an issue](https://github.com/raynanfelix/estudio-criativo/issues) with the agent, operating system, skill version and a minimal reproduction. Remove personal media, private transcripts and credentials before sharing.

