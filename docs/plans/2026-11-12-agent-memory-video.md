# Agent memory video implementation plan

**Goal:** Deliver the approved English narrated vertical video and improve the video plugin's guidance for illustrated stories.

**Architecture:** Use the existing AGILabs Remotion template in `video/agent-memory-dreaming/`. A bespoke `MemoryAdventure` component shares the same map and explorer across scenes; pure frame state drives the route, the wrong notebook, sleep, dream replay and corrected journey. Raster art supplies the world, character and sleeping scene; narration, captions and AGILabs branding retain the template's production pipeline.

**Tech Stack:** Remotion 4, React, TypeScript, image generation, existing Cartesia/Kokoro narration pipeline, ffmpeg.

**Risks:** Generated art must have coherent geography; sleeping is an illustrative metaphor for offline processing. Keep the source's scope and attribution. No publication or scheduling is included.

## 1. Prepare the approved content and assets

- Create `video/agent-memory-dreaming/script.md`, `factcheck.md`, `public/art/` and `caption.txt`.
- Preserve the approved 118-word English narration and link the original Anthropic article.
- Generate and visually inspect the overworld map, transparent explorer sprite atlas and bedroom scene.

## 2. Implement the story animation

- First create `test/memory-adventure.test.ts`; run `node --test test/memory-adventure.test.ts` and observe failure before implementing state.
- Create `src/anim/MemoryAdventure.state.ts` with bounded scene progress and explicit paths.
- Test that the wrong route returns west, the corrected route enters the mountain and exits east, and dream correction follows replay. Verify finite state before, during and after each scene, including short/missing beats.
- Create `src/anim/MemoryAdventure.tsx`, register it, and adapt `src/timeline.ts` and `src/settings.ts`.
- Run `npm test`, `npm run typecheck`, and `npm run lint`.

## 3. Narrate, inspect and render

- Use the configured English synthetic voice; use the plugin's Kokoro fallback if Cartesia is unavailable and disclose the actual engine.
- Run `npm run tts -- en`, `npm run audio-qa`, then `npm run lint` again.
- Render and inspect a still per scene plus frames every three seconds, including the one-way drop, sleep, dream and arrival.
- Render 1080x1920 MP4; run final audio QA and `npm run deliver`. Verify dimensions, duration, captions, poster, and loudness from the actual output.
- Stop only browser/render processes opened by this session.

## 4. Improve the plugin

- Update the source plugin's `skills/article-video/SKILL.md`, `skills/explainer-script/SKILL.md` and `skills/explainer-animation/SKILL.md` with narrow, reusable guidance: concept stories, visual continuity, illustrative metaphor vs empirical fact, and raster layers when appropriate.
- Preserve script approval, attribution, factual checks, captions, branding and delivery QA.
- Validate modified skills with `skill-creator/scripts/quick_validate.py` and inspect their diff.
