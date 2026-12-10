import * as THREE from "three";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";
import Lenis from "lenis";
import "lenis/dist/lenis.css";
import "@fontsource/archivo-black/400.css";
import "@fontsource/noto-kufi-arabic/400.css";
import "@fontsource/noto-kufi-arabic/700.css";
import "./style.css";
import { brand, flavors } from "./config.js";
import { createCan } from "./can.js";
import { createBackground } from "./background.js";

gsap.registerPlugin(ScrollTrigger);

const N = flavors.length;
const STEP = (Math.PI * 2) / N;
const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
const lerp = (a, b, t) => a + (b - a) * t;
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

// Read by scripts/site_qc.cjs to check the page from outside.
const state = { ready: false, webgl: false, active: -1, fps: 0, progress: 0, errors: [] };
window.__site3d = state;
let onActive = () => {}; // set once the 3D scene exists

buildPage();
setupScroll();
init().catch((error) => {
  state.errors.push(String(error));
  document.documentElement.classList.add("no-webgl");
  console.error(error);
});

// ---------- page ----------

function buildPage() {
  document.title = `${brand.name} — ${brand.productAr}`;
  document.querySelector("[data-brand]").textContent = brand.name;
  document.querySelector("[data-brand-ar]").textContent = brand.nameAr;

  const dots = document.querySelector("[data-dots]");
  dots.innerHTML = flavors
    .map((f, i) => `<li><button type="button" data-go="${i}" aria-label="${f.nameAr} ${f.name}"><span>${f.nameAr}</span></button></li>`)
    .join("");

  const main = document.querySelector("main");
  const panels = flavors
    .map(
      (f, i) => `
    <section class="panel flavor" id="flavor-${i}" data-index="${i}" aria-label="${f.nameAr}">
      <div class="copy">
        <span class="count" dir="ltr">${String(i + 1).padStart(2, "0")} — ${String(N).padStart(2, "0")}</span>
        <h2 class="name">${f.nameAr}</h2>
        <p class="en">${f.name.toUpperCase()}</p>
        <p class="line">${f.line}</p>
        <p class="note" dir="ltr">${f.note}</p>
      </div>
    </section>`
    )
    .join("");
  main.insertAdjacentHTML(
    "beforeend",
    `${panels}
    <section class="panel order" id="order" aria-label="${brand.cta}">
      <div class="copy">
        <h2 class="name">اختار نَفَسك</h2>
        <div class="choices">${flavors.map((f, i) => `<button type="button" data-go="${i}">${f.nameAr}</button>`).join("")}</div>
        <a class="cta big" href="${brand.ctaHref}">${brand.cta}</a>
        <p class="note">علامة تجريبية لعرض القدرات · Demo brand</p>
      </div>
    </section>`
  );
}

function setupScroll() {
  const smooth = new Lenis({ lerp: reduceMotion ? 1 : 0.09, smoothWheel: !reduceMotion });
  smooth.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((time) => smooth.raf(time * 1000));
  gsap.ticker.lagSmoothing(0);

  ScrollTrigger.create({
    trigger: "main",
    start: "top top",
    end: "bottom bottom",
    onUpdate: (self) => {
      state.progress = self.progress;
      document.querySelector(".progress span").style.transform = `scaleX(${self.progress})`;
    },
  });
  document.querySelectorAll(".panel").forEach((panel) => {
    ScrollTrigger.create({ trigger: panel, start: "top 60%", end: "bottom 40%", toggleClass: "in-view" });
  });
  document.addEventListener("click", (event) => {
    const go = event.target.closest("[data-go]");
    if (go) smooth.scrollTo(`#flavor-${go.dataset.go}`, { duration: reduceMotion ? 0 : 1.4 });
    const cta = event.target.closest('a[href^="#"]');
    if (cta && document.querySelector(cta.getAttribute("href"))) {
      event.preventDefault();
      smooth.scrollTo(cta.getAttribute("href"), { duration: reduceMotion ? 0 : 1.4 });
    }
  });
  return smooth;
}

// ---------- 3D ----------

async function init() {
  const canvas = document.querySelector("#scene");
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: "high-performance" });
  } catch (error) {
    document.documentElement.classList.add("no-webgl");
    setActive(0);
    return;
  }
  state.webgl = true;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.autoClear = false;

  // The label is painted with the web fonts: wait for them, or the first paint uses a fallback font.
  await Promise.all([
    document.fonts.load('400 64px "Archivo Black"'),
    document.fonts.load('700 64px "Noto Kufi Arabic"', "نفس"),
  ]);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(30, 1, 0.1, 100);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.fog = new THREE.Fog(0x000000, 6.5, 12.5);

  const key = new THREE.DirectionalLight(0xffffff, 1.6);
  key.position.set(3, 4, 5);
  const rim = new THREE.DirectionalLight(0xffffff, 2.4);
  rim.position.set(-4, 2, -5);
  scene.add(key, rim);

  const bg = createBackground();
  const cans = flavors.map((f) => createCan(f, renderer));
  cans.forEach((can) => scene.add(can));

  const layout = { center: new THREE.Vector3(), radius: 1.5, camZ: 7.5, row: { x: 0, y: 0, gap: 0.9, scale: 0.9 } };
  function resize() {
    const w = window.innerWidth;
    const h = window.innerHeight;
    const mobile = w < 760;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    bg.uniforms.uRes.value.set(w, h);
    // Right-to-left page: the copy sits on the right, the product on the left (on phones: product above the copy).
    layout.center.set(mobile ? 0 : -1.3, mobile ? 0.95 : 0, 0);
    layout.radius = mobile ? 1.0 : 1.5;
    layout.camZ = mobile ? 10 : 7.5;
    // Order section: the cans line up (above the copy on phones, beside it on desktop).
    // Depth fog follows the camera distance, so back cans dim but front cans stay bright on every screen.
    scene.fog.near = layout.camZ - 1.2;
    scene.fog.far = layout.camZ + 5.5;
    layout.row = mobile ? { x: 0, y: 1.65, gap: 0.62, scale: 0.55 } : { x: -1.45, y: 0.1, gap: 0.85, scale: 0.9 };
  }
  resize();
  window.addEventListener("resize", resize);

  const pointer = { x: 0, y: 0, tx: 0, ty: 0 };
  window.addEventListener("pointermove", (e) => {
    pointer.tx = (e.clientX / window.innerWidth - 0.5) * 2;
    pointer.ty = (e.clientY / window.innerHeight - 0.5) * 2;
  });

  // Smoothed scene values: scroll sets the targets, the loop eases toward them.
  const cur = { rot: 0, spread: 0, outro: 0, intro: 0 };
  gsap.to(cur, { intro: 1, duration: reduceMotion ? 0 : 1.6, ease: "expo.out", delay: 0.1 });
  gsap.from(".hero .reveal", { y: 40, opacity: 0, duration: 1.1, stagger: 0.08, ease: "power3.out", delay: 0.2 });

  function setActiveColors(k) {
    const [dark, mid, accent] = flavors[k].bg.map((c) => new THREE.Color(c));
    const tween = (target, color) => gsap.to(target, { r: color.r, g: color.g, b: color.b, duration: 1.1, ease: "power2.out" });
    tween(bg.uniforms.uDark.value, dark);
    tween(bg.uniforms.uMid.value, mid);
    tween(bg.uniforms.uAccent.value, accent);
    tween(scene.fog.color, dark);
    tween(rim.color, accent);
  }
  onActive = setActiveColors;
  setActive(0, true);

  const focus = new THREE.Vector3();
  let frames = 0;
  let last = performance.now();
  gsap.ticker.add(() => {
    if (document.hidden) return;
    const now = performance.now();
    frames += 1;
    if (now - last >= 1000) {
      state.fps = Math.round((frames * 1000) / (now - last));
      frames = 0;
      last = now;
    }
    const t = now / 1000;
    const s = state.progress * (N + 1); // 0 = hero, k + 1 = flavour k, N + 1 = order
    const f = clamp(s - 1, 0, N - 1);
    const outro = clamp(s - N, 0, 1);
    const ease = reduceMotion ? 1 : 0.08;
    cur.rot = lerp(cur.rot, -f * STEP, ease);
    cur.spread = lerp(cur.spread, clamp(s, 0, 1), ease);
    cur.outro = lerp(cur.outro, outro, ease);
    pointer.x = lerp(pointer.x, pointer.tx, 0.05);
    pointer.y = lerp(pointer.y, pointer.ty, 0.05);
    setActive(Math.round(f));

    const radius = lerp(0.42, layout.radius, cur.spread);
    const u = cur.outro * cur.outro * (3 - 2 * cur.outro); // smoothstep: ring → line-up at the order section
    cans.forEach((can, i) => {
      const a = i * STEP + cur.rot;
      const front = (Math.cos(a) + 1) / 2; // 1 at the front of the ring, 0 at the back
      const hero = front ** 4;
      const lift = reduceMotion ? 0 : Math.sin(t * 1.2 + i) * 0.04;
      const ring = [layout.center.x + Math.sin(a) * radius, layout.center.y + lift, layout.center.z + Math.cos(a) * radius];
      const row = [layout.row.x + (i - (N - 1) / 2) * layout.row.gap, layout.row.y + lift, 0];
      can.position.set(lerp(ring[0], row[0], u), lerp(ring[1], row[1], u), lerp(ring[2], row[2], u));
      can.scale.setScalar(lerp(lerp(0.62, 1.15, hero), layout.row.scale, u) * cur.intro);
      const idle = reduceMotion ? 0 : ((t * 0.5 + i * 1.7) % (Math.PI * 2)) - Math.PI;
      const facing = (reduceMotion ? 0 : Math.sin(t * 0.6 + i) * 0.3) + pointer.x * 0.45;
      const weight = Math.max(hero, u);
      can.rotation.set(pointer.y * 0.12 * weight, lerp(idle, facing, weight), lerp(0.08, 0, weight) * Math.sin(i));
    });

    camera.position.set(pointer.x * 0.25, -pointer.y * 0.15, layout.camZ);
    camera.lookAt(0, 0, 0);
    focus.copy(layout.center).project(camera);
    bg.uniforms.uFocus.value.set((focus.x + 1) / 2, (focus.y + 1) / 2);
    bg.uniforms.uTime.value = t;

    renderer.clear();
    renderer.render(bg.scene, bg.camera);
    renderer.clearDepth();
    renderer.render(scene, camera);
  });
  state.ready = true;
}

// ---------- active flavour (DOM + colours) ----------

function setActive(k, force = false) {
  if (k === state.active && !force) return;
  state.active = k;
  const f = flavors[k];
  const root = document.documentElement.style;
  root.setProperty("--accent", f.label.accent);
  root.setProperty("--ink", f.label.ink);
  root.setProperty("--base", f.bg[1]);
  document.querySelectorAll("[data-dots] button").forEach((b, i) => {
    b.classList.toggle("active", i === k);
    b.setAttribute("aria-current", i === k ? "true" : "false");
  });
  document.querySelector("[data-counter]").textContent = `${String(k + 1).padStart(2, "0")} / ${String(N).padStart(2, "0")}`;
  onActive(k);
}

