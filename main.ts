// news-image-20261126 entrypoint.
// Copies the front-page image for Thursday 26 November 2026 to the
// output directory as entry.png. No network, no randomness: the same
// bytes are written on every run.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = resolve(here, "entry.png");
const outDir = resolve(process.env.MAKEFUN_OUTPUT_DIR || "/output");
const target = join(outDir, "entry.png");

// Validate the source image before copying: PNG signature plus the
// IHDR width/height must be 1024x1024, as the competition requires.
const bytes = readFileSync(source);
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(PNG_SIG)) {
  throw new Error("entry.png is not a PNG file");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// Verify the copy byte for byte: same length and same sha256 as the
// source, so a truncated or partial write can never pass silently.
const copied = readFileSync(target);
const digest = (b: Buffer) => createHash("sha256").update(b).digest("hex");
if (copied.length !== bytes.length || digest(copied) !== digest(bytes)) {
  throw new Error("output entry.png does not match the source byte for byte");
}
console.log(`wrote ${target} (${width}x${height}, ${copied.length} bytes, sha256 ${digest(copied)})`);
