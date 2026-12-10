---
description: "Build an interactive 3D product website for a client from the tested template: plan, assets, build, browser QC, private preview. Deploys only with Ali's yes."
argument-hint: "<client> <site-name> [what the site must do]"
---

Build a 3D product site: $ARGUMENTS

1. Read `.claude/skills/web3d/SKILL.md` and the client's `brand-bible.md`. Use only verified claims.
2. Write `clients/<client>/sites/<site>/plan.md` (Arabic for Ali):
   - the goal and the one action the site must drive;
   - the products and the assets needed (artwork, fonts, models), with what is missing;
   - the scroll story section by section, and what makes it only this brand's;
   - the rights checks (no copying a reference site).

   Ask Ali for what is missing, and stop there if the artwork isn't available.
3. Copy the template without its build folders, then install:
   `mkdir -p clients/<client>/sites/<site> && tar -C templates/site3d --exclude=node_modules --exclude=dist --exclude=qc -cf - . | tar -C clients/<client>/sites/<site> -xf -`
   then `npm install` in that folder.
4. Put all content in `src/config.js`. Change the engine only where the plan needs it. For a non-can product, follow the asset pipeline in the skill: any paid Higgsfield step is quoted first and needs Ali's yes.
5. Run `npm run build` in the site folder, then from the agency root `node scripts/site_qc.cjs clients/<client>/sites/<site>/dist`. Look at every screenshot and fix what you see. Repeat until there are no errors and every stage looks right on desktop and phone.
6. Show Ali the screenshots and offer a private preview (an artifact page, or a Vercel preview if the viewer blocks WebGL). Publishing or deploying anywhere needs Ali's explicit yes, every time.
