import * as THREE from "three";
import { brand } from "./config.js";

// A 250 ml-style can built from code: a printed body, a metal shoulder and lid, a metal base and a pull tab.
// Units: the can is about 1.5 tall and 0.66 wide. Swap for a GLB (see the web3d skill) when the client has a real model.
const R = 0.33;
const BODY_H = 1.2;

const metal = new THREE.MeshStandardMaterial({ color: 0xd7d8dc, metalness: 1, roughness: 0.22, side: THREE.DoubleSide });

function lathe(points, segments = 96) {
  return new THREE.LatheGeometry(points.map(([x, y]) => new THREE.Vector2(x, y)), segments);
}

const topGeometry = lathe([
  [R, 0.6], [0.326, 0.64], [0.304, 0.69], [0.291, 0.716], [0.293, 0.736], [0.298, 0.746],
  [0.291, 0.752], [0.282, 0.746], [0.279, 0.726], [0.0, 0.726],
]);
const baseGeometry = lathe([
  [0.0, -0.69], [0.2, -0.682], [0.268, -0.714], [0.29, -0.722], [0.312, -0.702], [0.33, -0.645], [R, -0.6],
]);
const bodyGeometry = new THREE.CylinderGeometry(R, R, BODY_H, 128, 1, true);
const tabGeometry = new THREE.CapsuleGeometry(0.045, 0.12, 6, 16);

/** Paints the label on a canvas; the texture wraps once around the body, centred at the front. */
export function paintLabel(flavor, size = 2048) {
  const width = size;
  const height = Math.round(size / ((2 * Math.PI * R) / BODY_H)); // keep the print undistorted
  const canvas = document.createElement("canvas");
  canvas.width = width;
  canvas.height = height;
  const g = canvas.getContext("2d");
  const { base, ink, accent } = flavor.label;
  const cx = width / 2;

  const shade = g.createLinearGradient(0, 0, 0, height);
  shade.addColorStop(0, base);
  shade.addColorStop(0.5, base);
  shade.addColorStop(1, "#000000");
  g.fillStyle = base;
  g.fillRect(0, 0, width, height);
  g.globalAlpha = 0.35;
  g.fillStyle = shade;
  g.fillRect(0, 0, width, height);
  g.globalAlpha = 1;

  // Accent bands top and bottom, and a thin rule.
  g.fillStyle = accent;
  g.fillRect(0, height * 0.08, width, height * 0.018);
  g.fillRect(0, height * 0.9, width, height * 0.018);

  // Brand wordmark, big and centred.
  g.textAlign = "center";
  g.textBaseline = "middle";
  g.fillStyle = ink;
  // The front third of the canvas is what faces the viewer: keep the main print inside it.
  g.font = `400 ${Math.round(height * 0.13)}px "Archivo Black", Impact, sans-serif`;
  g.fillText(brand.name, cx, height * 0.3);

  // Flavour in Arabic (accent) and English.
  g.direction = "rtl";
  g.fillStyle = accent;
  g.font = `700 ${Math.round(height * 0.16)}px "Noto Kufi Arabic", sans-serif`;
  g.fillText(flavor.nameAr, cx, height * 0.55);
  g.direction = "ltr";
  g.fillStyle = ink;
  g.font = `400 ${Math.round(height * 0.038)}px "Archivo Black", sans-serif`;
  g.fillText(`${flavor.name.toUpperCase()} · ${brand.product.toUpperCase()}`, cx, height * 0.74);
  g.font = `400 ${Math.round(height * 0.035)}px "Archivo Black", sans-serif`;
  g.globalAlpha = 0.75;
  g.fillText(brand.size, cx, height * 0.82);
  g.globalAlpha = 1;

  // Vertical side text, seen when the can turns.
  for (const x of [width * 0.2, width * 0.8]) {
    g.save();
    g.translate(x, height / 2);
    g.rotate(-Math.PI / 2);
    g.fillStyle = ink;
    g.globalAlpha = 0.6;
    g.font = `400 ${Math.round(height * 0.045)}px "Archivo Black", sans-serif`;
    g.fillText(`${brand.name} — ${brand.product.toUpperCase()} — ${brand.name}`, 0, 0);
    g.restore();
  }
  return canvas;
}

export function createCan(flavor, renderer) {
  const texture = new THREE.CanvasTexture(paintLabel(flavor));
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.wrapS = THREE.RepeatWrapping;
  texture.offset.x = 0.5; // the cylinder's UV seam starts at the front: move the label centre there
  texture.anisotropy = renderer.capabilities.getMaxAnisotropy();

  const label = new THREE.MeshPhysicalMaterial({
    map: texture,
    metalness: 0.45,
    roughness: 0.3,
    clearcoat: 1,
    clearcoatRoughness: 0.12,
  });

  const can = new THREE.Group();
  can.add(new THREE.Mesh(bodyGeometry, label));
  can.add(new THREE.Mesh(topGeometry, metal));
  can.add(new THREE.Mesh(baseGeometry, metal));
  const tab = new THREE.Mesh(tabGeometry, metal);
  tab.rotation.set(Math.PI / 2, 0, Math.PI / 2);
  tab.scale.set(1, 1, 0.18);
  tab.position.set(0.05, 0.735, 0);
  can.add(tab);
  can.userData.flavor = flavor;
  return can;
}
