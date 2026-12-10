#!/usr/bin/env node
/*
 * QC for interactive 3D sites: opens the built site in Chromium, on desktop and phone, scrolls through it,
 * saves a screenshot at each stage, and reports console errors, failed requests, WebGL state and frame rate.
 *
 *   node scripts/site_qc.cjs <dist folder or URL> [--out <folder>] [--stops 0,0.2,0.4,0.6,0.8,1] [--wait 2500]
 *
 * A site built from templates/site3d exposes window.__site3d = { ready, webgl, active, fps, errors }.
 * Exit code 1 when there are errors. Judge the screenshots yourself: numbers can't tell you if it looks good.
 * Headless Chromium draws WebGL in software, so the fps here is far below a real phone: compare runs, not devices.
 */
const fs = require("fs");
const http = require("http");
const path = require("path");
const { chromium, devices } = require("playwright");

const args = process.argv.slice(2);
const option = (name, fallback) => {
  const i = args.indexOf(`--${name}`);
  return i >= 0 ? args[i + 1] : fallback;
};
const target = args[0];
if (!target) {
  console.error("usage: node scripts/site_qc.cjs <dist folder or URL> [--out folder] [--stops 0,0.5,1] [--wait 2500]");
  process.exit(2);
}
const outDir = path.resolve(option("out", path.join(fs.existsSync(target) ? path.dirname(path.resolve(target)) : ".", "qc")));
const stops = option("stops", "0,0.2,0.4,0.6,0.8,1").split(",").map(Number);
const wait = Number(option("wait", "2500"));

const TYPES = { ".html": "text/html", ".js": "text/javascript", ".css": "text/css", ".woff": "font/woff", ".woff2": "font/woff2",
  ".png": "image/png", ".jpg": "image/jpeg", ".webp": "image/webp", ".glb": "model/gltf-binary", ".ktx2": "image/ktx2",
  ".svg": "image/svg+xml", ".json": "application/json", ".hdr": "application/octet-stream", ".mp3": "audio/mpeg" };

function serve(folder) {
  return new Promise((resolve) => {
    const server = http.createServer((req, res) => {
      const clean = decodeURIComponent(req.url.split("?")[0]);
      let file = path.join(folder, clean.endsWith("/") ? clean + "index.html" : clean);
      if (!file.startsWith(folder) || !fs.existsSync(file)) { res.writeHead(404); return res.end("not found"); }
      res.writeHead(200, { "Content-Type": TYPES[path.extname(file)] || "application/octet-stream" });
      fs.createReadStream(file).pipe(res);
    });
    server.listen(0, "127.0.0.1", () => resolve(server));
  });
}

async function run() {
  let server;
  let url = target;
  if (fs.existsSync(target)) {
    server = await serve(path.resolve(target));
    url = `http://127.0.0.1:${server.address().port}/`;
  }
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch({ args: ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"] });
  const report = { url, when: new Date().toISOString(), runs: [] };
  const profiles = [
    { name: "desktop", context: { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 } },
    { name: "phone", context: { ...devices["iPhone 14"] } },
  ];
  for (const profile of profiles) {
    const context = await browser.newContext(profile.context);
    const page = await context.newPage();
    const run = { profile: profile.name, consoleErrors: [], pageErrors: [], failedRequests: [], shots: [] };
    page.on("console", (m) => m.type() === "error" && run.consoleErrors.push(m.text()));
    page.on("pageerror", (e) => run.pageErrors.push(String(e)));
    page.on("requestfailed", (r) => run.failedRequests.push(`${r.url()} ${r.failure() && r.failure().errorText}`));
    page.on("response", (r) => r.status() >= 400 && run.failedRequests.push(`${r.url()} HTTP ${r.status()}`));
    const started = Date.now();
    await page.goto(url, { waitUntil: "load" });
    await page.waitForFunction(() => !window.__site3d || window.__site3d.ready || window.__site3d.errors.length, null, { timeout: 30000 }).catch(() => {});
    run.readyMs = Date.now() - started;
    const height = await page.evaluate(() => document.documentElement.scrollHeight - window.innerHeight);
    for (const stop of stops) {
      await page.evaluate((y) => window.scrollTo(0, y), Math.round(height * stop));
      await page.waitForTimeout(wait);
      const file = path.join(outDir, `${profile.name}_${String(Math.round(stop * 100)).padStart(3, "0")}.png`);
      await page.screenshot({ path: file });
      const s = await page.evaluate(() => window.__site3d && { ...window.__site3d });
      run.shots.push({ stop, file, active: s && s.active, fps: s && s.fps });
    }
    run.state = await page.evaluate(() => window.__site3d && { ...window.__site3d });
    report.runs.push(run);
    await context.close();
  }
  await browser.close();
  if (server) server.close();
  fs.writeFileSync(path.join(outDir, "report.json"), JSON.stringify(report, null, 2));

  let problems = 0;
  for (const run of report.runs) {
    const st = run.state || {};
    console.log(`\n[${run.profile}] ready in ${run.readyMs} ms · webgl ${st.webgl} · ready ${st.ready} · fps(software) ${st.fps}`);
    for (const shot of run.shots) console.log(`  ${String(shot.stop).padEnd(4)} active=${shot.active} fps=${shot.fps}  ${shot.file}`);
    const issues = [...run.pageErrors, ...run.consoleErrors, ...run.failedRequests, ...((st.errors) || [])];
    if (run.state && !st.ready) issues.push("scene never became ready");
    if (run.state && !st.webgl) issues.push("no WebGL: the fallback was shown");
    issues.forEach((issue) => console.log(`  ✗ ${issue}`));
    problems += issues.length;
  }
  console.log(problems ? `\n${problems} issue(s)` : "\n✓ no errors (now look at the screenshots)");
  process.exit(problems ? 1 : 0);
}

run().catch((error) => {
  console.error(error);
  process.exit(2);
});
