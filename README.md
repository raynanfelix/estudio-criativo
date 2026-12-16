# Estúdio Criativo

**A video editing and motion design skill for AI agents.** Turn recorded footage, a product brief or a reference video into a script, a shot plan or an edited video. The workflow connects what the audience hears to what they see, from the first line to the final cut.

[Download the skill ZIP](https://github.com/raynanfelix/estudio-criativo/releases/latest/download/estudio-criativo.zip) · [Browse 15 editing styles](skills/estudio-criativo/references/estilos.md) · [Read the skill](skills/estudio-criativo/SKILL.md) · [Releases](https://github.com/raynanfelix/estudio-criativo/releases)

## Quick install

Install [Node.js and npm](https://nodejs.org/) and Git. Open a terminal in your project and run the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add raynanfelix/estudio-criativo
```

Choose the agent and installation scope when prompted. Restart your agent or open a new session if the skill is not visible. The CLI installs the workflow and its bundled resources. Rendering tools are separate.

### Choose your agent

These commands install a user-level copy. Omit `-g` to keep it in the current project. Review the files before installing third-party skills.

| Agent | Command |
| --- | --- |
| OpenAI Codex | `npx skills add raynanfelix/estudio-criativo -g -a codex --copy` |
| Claude Code | `npx skills add raynanfelix/estudio-criativo -g -a claude-code --copy` |
| Cursor | `npx skills add raynanfelix/estudio-criativo -g -a cursor --copy` |
| GitHub Copilot | `npx skills add raynanfelix/estudio-criativo -g -a github-copilot --copy` |
| Gemini CLI | `npx skills add raynanfelix/estudio-criativo -g -a gemini-cli --copy` |

For several agents in one command:

```sh
npx skills add raynanfelix/estudio-criativo -g -a codex claude-code cursor github-copilot gemini-cli --copy
```

For other supported agents, use the interactive installer. If you prefer an npm-installed CLI, run these commands instead:

```sh
npm install -g skills
skills add raynanfelix/estudio-criativo
```

### ChatGPT and other upload-based apps

1. Download [estudio-criativo.zip](https://github.com/raynanfelix/estudio-criativo/releases/latest/download/estudio-criativo.zip) from Releases. Use the skill archive rather than GitHub's repository source archive.
2. In eligible ChatGPT workspaces, open **Skills → Add → Upload from your computer**. Select the downloaded package and follow the review prompts. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for availability and administrator controls.
3. In another compatible app, use its skill importer or unpack the archive into the app's skills directory. Keep the `estudio-criativo/SKILL.md` layout intact.
4. Start a new conversation and ask the agent to use Estúdio Criativo. Installing a CLI skill on your computer does not automatically install it in a cloud workspace.

If the host lacks file execution, video decoding, image generation or audio tools, request a script and an editable production plan. Rendering requires a compatible environment. The source playbooks are primarily in Brazilian Portuguese. You can prompt in English or another language and specify the audience language separately.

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

## How the workflow works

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

## Optional local production tools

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

## Updates and removal

```sh
npx skills list -g
npx skills update estudio-criativo -g
npx skills remove estudio-criativo -g
```

Omit `-g` for project installs. For manual installs, back up personal files and replace the skill folder with the latest release. If you cannot find the skill, confirm the installation scope, restart the agent and check whether your workspace allows custom skills.

## Feedback

[Open an issue](https://github.com/raynanfelix/estudio-criativo/issues) with the agent, operating system, skill version and a minimal reproduction. Remove personal media, private transcripts and credentials before sharing.

