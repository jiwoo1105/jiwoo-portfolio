# ETRI Portfolio Implementation Plan

> **For agentic workers:** Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Add the approved ETRI project above the robot-learning project with an overview video, stage videos, readable explanations and responsive layouts.
**Architecture:** Extend the existing bilingual Python static-site builder and reuse its header, theme, cards and accessibility behavior. Add ETRI-specific content, media and a responsive section renderer.
**Tech Stack:** Python standard library, HTML, CSS, JavaScript, FFmpeg.
**Spec:** docs/superpowers/specs/2026-12-06-etri-portfolio-design.md

## Global Constraints
- Keep current project order after the new ETRI project.
- Preserve existing work and production inference results.
- Use actual G010 output videos; do not fabricate motion or metrics.
- Add Korean and English content, ETRI affiliation, GitHub link.
- Intro uses the approved full-pipeline ten-second overview.
- Native video controls, mobile layout, dark theme, no automatic full-demo download.

## Review Focus
- A narrow screen must not crop captions, diagram text or videos.
- Stage players must load correct media and play after interaction.
- New featured card must not move an existing featured project into Other projects.
- Non-JavaScript users must still have playable videos and readable content.
- Asset paths must work under the GitHub Pages repository prefix and in both languages.

## Tasks
- [x] Prepare web MP4s and posters from approved overview and actual stage outputs; record sources and hashes in assets/etri/manifest.json; decode and probe every file.
- [x] Add content/etri_content.py, integrate content/site_content.py, scripts/build.py and assets/etri.css. Generate both languages. Use real annotation excerpts and distinguish stage visualization from algorithm execution order.
- [ ] Run scripts/check.py, browser checks for 360/390/768/1440px, dark mode and media playback. Review screenshots and source diff. Commit the complete, verified change and deploy through existing Pages workflow within the user's requested site-update scope.

## Decisions
- Implement inline as requested; no extra design approval because the user approved this exact composition.
- Use the existing Pretendard typography and theme variables; no separate design system.

## Verification so far
- 11 MP4 files probed and fully decoded without errors.
- 18 generated pages and 1,088 asset/link references passed scripts/check.py.
- Chromium: 360, 390, 768, 1440 px KO/EN layouts, card order, dark theme, 11 player starts and JSON disclosure passed (23 recorded checks).
- Desktop and mobile screenshots inspected. Native controls remain available without JavaScript.
