import * as THREE from "three";

// A full-screen shader: three flavour colours flowing as soft noise, a light pool behind the product, grain.
const vertexShader = /* glsl */ `
  varying vec2 vUv;
  void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }
`;

const fragmentShader = /* glsl */ `
  varying vec2 vUv;
  uniform float uTime;
  uniform vec2 uRes;
  uniform vec2 uFocus;      // where the product sits, in 0..1 screen space
  uniform vec3 uDark;
  uniform vec3 uMid;
  uniform vec3 uAccent;

  vec3 permute(vec3 x) { return mod(((x * 34.0) + 1.0) * x, 289.0); }
  float snoise(vec2 v) {
    const vec4 C = vec4(0.211324865405187, 0.366025403784439, -0.577350269189626, 0.024390243902439);
    vec2 i = floor(v + dot(v, C.yy));
    vec2 x0 = v - i + dot(i, C.xx);
    vec2 i1 = (x0.x > x0.y) ? vec2(1.0, 0.0) : vec2(0.0, 1.0);
    vec4 x12 = x0.xyxy + C.xxzz;
    x12.xy -= i1;
    i = mod(i, 289.0);
    vec3 p = permute(permute(i.y + vec3(0.0, i1.y, 1.0)) + i.x + vec3(0.0, i1.x, 1.0));
    vec3 m = max(0.5 - vec3(dot(x0, x0), dot(x12.xy, x12.xy), dot(x12.zw, x12.zw)), 0.0);
    m = m * m; m = m * m;
    vec3 x = 2.0 * fract(p * C.www) - 1.0;
    vec3 h = abs(x) - 0.5;
    vec3 ox = floor(x + 0.5);
    vec3 a0 = x - ox;
    m *= 1.79284291400159 - 0.85373472095314 * (a0 * a0 + h * h);
    vec3 g;
    g.x = a0.x * x0.x + h.x * x0.y;
    g.yz = a0.yz * x12.xz + h.yz * x12.yw;
    return 130.0 * dot(m, g);
  }

  void main() {
    vec2 uv = vUv;
    vec2 p = (uv - 0.5) * vec2(uRes.x / uRes.y, 1.0);
    float t = uTime * 0.05;
    float n = snoise(p * 1.4 + vec2(t, -t)) * 0.5 + 0.5;
    float n2 = snoise(p * 2.6 - vec2(t * 1.7, t)) * 0.5 + 0.5;
    vec3 col = mix(uDark, uMid, smoothstep(0.15, 0.95, n));
    col = mix(col, uAccent, smoothstep(0.72, 1.0, n2) * 0.22);

    // Light pool behind the product.
    vec2 f = (uFocus - 0.5) * vec2(uRes.x / uRes.y, 1.0);
    float pool = exp(-3.2 * dot(p - f, p - f));
    col += uAccent * pool * 0.35;

    // Vignette and film grain.
    col *= mix(0.55, 1.0, smoothstep(1.25, 0.2, length(p)));
    float grain = fract(sin(dot(uv * uRes + uTime, vec2(12.9898, 78.233))) * 43758.5453);
    col += (grain - 0.5) * 0.035;
    gl_FragColor = vec4(col, 1.0);
    #include <colorspace_fragment>
  }
`;

export function createBackground() {
  const uniforms = {
    uTime: { value: 0 },
    uRes: { value: new THREE.Vector2(1, 1) },
    uFocus: { value: new THREE.Vector2(0.35, 0.5) },
    uDark: { value: new THREE.Color() },
    uMid: { value: new THREE.Color() },
    uAccent: { value: new THREE.Color() },
  };
  const material = new THREE.ShaderMaterial({ vertexShader, fragmentShader, uniforms, depthWrite: false, depthTest: false });
  const scene = new THREE.Scene();
  scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), material));
  const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  return { scene, camera, uniforms };
}
