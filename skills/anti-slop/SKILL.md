---
name: anti-slop
description: Ban the visual tells of AI-generated web design (pills, gradients, eyebrows, fake UI, soft radii, Inter by default...). Use whenever you build, edit or review a website, landing page or web UI.
---

# Anti AI-slop web design rules

Everything below is banned by default. Use one only for the exception listed, and say why. In doubt, don't.

## The 20 indicators

1. **Tags and pills** (rounded-full badges, chips). Only for a real filter or selected state, or a status that carries data.
2. **Excessive italics.** One italic max per page, only for the title of a work, a quote or a foreign word.
3. **Instrument Serif** and any trendy editorial serif used as an accent. Only if the brand itself uses it.
4. **Negative letter-spacing everywhere.** Only on large display headings (48px and up), never on body or small text.
5. **Over-detailed fake UI** (mock windows, traffic-light dots, fake dashboards). Only a real screenshot or a real fragment of the product.
6. **Overused dividers** (1px rules between everything). Only in real tables and lists; otherwise use space or a tone step.
7. **Piles of colour shades and opacities** (rgba soup, 50-900 scales). Max the 2 colours below, plus ink, ground and a few tints.
8. **Bordered containers** (1px outlined cards around everything). Only for form fields and real tables; separate surfaces by tone.
9. **Over-detailed diagrams.** Only if the diagram carries information the text can't; keep it simple.
10. **Verbose, redundant text.** One idea per sentence, no filler, no repeating the heading in the paragraph.
11. **Code breadcrumbs** (`~/`, `$ `, `> _`, `// label` as decoration). Only in real code or terminal content.
12. **Section numbering** (01 / 02 / 03, "Step 1"). Only a real `<ol>` where order matters.
13. **Eyebrows** (small label above a heading). Never; put it in the heading or drop it.
14. **Dithering, grain, noise textures.** Only if it is the brand's identity.
15. **ASCII images, box-drawing art.** Only in real terminal output.
16. **Squircles, big soft radii** (16px+ on everything). Pick one radius (square or fully round) and keep it.
17. **Excessive monospace.** Only in real code blocks.
18. **ALL CAPS subtitles, tiny tracked uppercase labels.** Sentence case; caps only for a short real acronym.
19. **Gradient backgrounds** (and gradient text, blobs, glows). Flat colour or a real photo; only a neutral scrim under text on a photo.
20. **Periods at the end of titles.** No final period on headings, buttons, labels.

## Other tells, same rule

- Glassmorphism, backdrop-blur, floating pill navbar.
- Shadows and glows on resting elements.
- Icon-in-a-tinted-square feature cards; rows of identical cards (bento included).
- Violet/indigo "AI" palette; yellow-cream + terracotta palette; dark neon on black by default.
- Inter, Poppins or Space Grotesk as the unconsidered default. Choose a face for the subject, max 2 families.
- Emoji as icons or bullets.
- Pulsing "live" dots, shimmer, floating blobs, scroll fade-in on everything.
- Fake stats, fake logos ("Trusted by"), fake testimonials.
- Stock copy: "seamless", "elevate", "unlock", "supercharge", "all-in-one".
- The template: centred hero + subtitle + two buttons + three feature cards.
- "Loading..." copy with trailing ellipses as personality.

## Colour rule

- One **muted** main colour: calm, low saturation, carries about 90% of the surface (ground, text, surfaces) as tone steps of the same hue.
- One **expressive** colour: strong, saturated, used sparingly for the main action and at most one or two key accents. Never as a background field, never in a gradient.
- Nothing else. Error and success states are the only exception and stay minimal.
- Ink on ground must pass WCAG AA; running text in full ink, not soft grey.

## Before calling the page done

Screenshot it at 1440px and 390px. Go through the 20 indicators one by one on the screenshot, not on the code. Fix every hit.
