---
name: web3d
description: "How the agency builds interactive 3D product websites (scroll-driven WebGL product showcases like award-winning launch sites) - stack, architecture, 3D asset pipeline, scroll choreography, shaders and light, performance budget, accessibility and SEO, fallbacks, browser QC and deploy. Use when a client wants a 3D product site, a launch page, or a WebGL product configurator, and with the /site3d command."
---

# Interactive 3D product sites

The product lives in the browser as a real 3D object that scrolling turns, swaps and relights. It is not a video. Example of the genre: [CIAO ENERGY launch site by Skaald](https://www.awwwards.com/sites/ciao-energy-launch-website) (Webflow + Three.js, Awwwards Site of the Day and Developer Award, 2026). We learn from the genre; we never copy a site's design, models or code.

## Starting point
`templates/site3d/` is a working, tested engine: Three.js + GSAP ScrollTrigger + Lenis, built with Vite, right-to-left Arabic first.
- **All client content is in `src/config.js`** (brand, products, colours, copy). Change the engine only when the idea needs it.
- `src/can.js` builds a can from code with a painted label. Other shapes: load a GLB instead (see the asset pipeline below).
- `src/background.js` is a full-screen shader (flowing colours, a light pool, grain), recoloured per product.
- `src/main.js` holds the choreography: a ring of products, scroll turns it, the front one becomes the hero, the last section lines them up.
- It exposes `window.__site3d` for `scripts/site_qc.cjs`.

## Stack choices
| Need | Use |
|---|---|
| Custom, award level, full control | Three.js + GSAP + Lenis (our template) |
| The client wants to edit text and pages themselves | Webflow or another CMS for the page, and our Three.js bundle embedded on it |
| A React codebase already exists | React Three Fiber + drei, with the same principles |
| A quick pitch mock-up with no code | Spline, then rebuild in Three.js for production |

## The 3D asset pipeline (the part that decides quality)
1. **Simple shapes** (cans, bottles, jars, boxes): build them from code (lathe, cylinder, extrude) with the client's real label artwork as a texture. The artwork must come from the client's design files, at print resolution. Never redraw a real logo.
2. **Complex shapes** (pouches, shoes, devices): a GLB model, from one of three sources:
   - the client's CAD or packaging files;
   - a 3D artist in Blender;
   - Higgsfield photo-to-3D (paid; load `/photo-to-3d-model` with `get_preset_instructions` first, quote, and get Ali's yes).

   Clean it in Blender: real-world scale, the origin at the base, under 50k triangles, PBR materials.
3. **Optimise:** `npx @gltf-transform/cli optimize in.glb out.glb --compress meshopt --texture-compress ktx2` (or webp). Target under 2–3 MB per hero model.
4. **Light:** PMREM from RoomEnvironment for clean studio reflections, or one HDRI (`.hdr`, 1k is enough). Add one key light and one coloured rim light per product.
5. **Product truth:** the shape, colours and label in 3D must match the real product. Check them against a photo side by side before showing the client.

## Choreography rules
- One continuous idea per scroll, mapped to sections: hero, one section per product, then the call to action.
- Scroll sets targets; the render loop eases toward them. Never jump the 3D straight to the scroll position.
- The hero object always faces the viewer enough to read the label. Background objects turn on their own.
- Colour changes: tween the shader colours, fog, rim light and CSS variables together (about 1.1 s).
- Text lives in HTML, never in the canvas: it is readable by search engines, translatable and accessible.
- Right-to-left: the copy goes on the right and the product on the left. On phones the product goes on top and the copy at the bottom, over a scrim.

## Performance budget (test on a mid-range phone)
- 60 fps on a recent iPhone, 30+ on a mid Android.
- Device pixel ratio capped at 2.
- The JS bundle under about 250 KB gzip before 3D assets; the template is about 190 KB.
- Rendering pauses when the tab is hidden. One renderer, shared geometries, no shadow maps unless they carry the idea (a baked contact shadow is cheaper).
- Load fonts before painting any canvas label. Lazy-load extra models after the first screen.

## Accessibility, SEO and fallbacks
- Respect `prefers-reduced-motion`: no smooth scroll, no idle spin.
- Every product button is a real `<button>` with a name. Focus must be visible.
- Without WebGL, the page shows a notice and still reads as a page. For production, also add a static poster image of the product (a QC screenshot works) so the page is never empty.
- Fill the title, description and social preview image. For SEO, render section text statically when the site goes on a CMS.

## QC (never show a client an unchecked build)
1. `npm run build` in the site folder, then from the agency root: `node scripts/site_qc.cjs <site folder>/dist`.
2. It opens desktop and iPhone viewports, scrolls through each stage, and saves screenshots plus `report.json` (console errors, failed requests, WebGL, fps).
3. Look at every screenshot yourself. Check that labels aren't clipped, text doesn't collide with products, the right-to-left order is right (`dir="ltr"` on numbers like 01 — 04), and colours change per product.
4. Headless fps is software rendering and far below real devices. Compare runs with each other; confirm on a real phone through a preview link.

## Deploy (only with Ali's explicit yes)
- Preview: a private Claude artifact page (`publish_files` with the `dist` files) or a Vercel preview. Note: the artifact viewer may not allow WebGL on every account. When it shows the notice, use a Vercel preview.
- Production: Vercel or the client's host. Ali approves the deploy and the domain, each time.

## What Claude Code does and doesn't
- **Does:** all the code (scene, shaders, choreography, page, responsive layout, accessibility), label textures from supplied artwork, optimisation commands, QC, deploy.
- **Needs from outside:** the real artwork files and brand fonts (licensed for web), complex 3D models (an artist, CAD or Higgsfield), sound if the idea uses it, and a human on a real phone for the final feel.
