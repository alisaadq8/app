import { defineConfig } from "vite";

// Relative base so the built site works from any folder, a CDN or an artifact page.
export default defineConfig({
  base: "./",
  build: { target: "es2020", chunkSizeWarningLimit: 900 },
});
