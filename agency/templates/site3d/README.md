# site3d — interactive 3D product site template

A scroll-driven WebGL product showcase: a ring of products that scrolling turns, the front one becomes the hero, the colours and copy change per product, and the last section lines them up with a call to action. Arabic, right-to-left first. NAFAS is a fictional demo brand.

```bash
npm install
npm run dev        # local preview
npm run build      # dist/, relative paths, works from any folder or host
node ../../scripts/site_qc.cjs dist   # browser QC: desktop + iPhone screenshots and an error report
```

| File | What it holds |
|---|---|
| `src/config.js` | Everything client-specific: brand, products, colours, copy |
| `src/can.js` | The can built from code, and the painted label |
| `src/background.js` | The full-screen colour shader |
| `src/main.js` | Scene, light, scroll choreography, page building, fallbacks |
| `src/style.css` | Layout (right-to-left), phone layout, reduced motion, no-WebGL notice |

Stack: Three.js, GSAP ScrollTrigger, Lenis and Vite, with fonts bundled from Fontsource (no external requests). See `.claude/skills/web3d/SKILL.md` for the asset pipeline, the performance budget and the QC rules.
