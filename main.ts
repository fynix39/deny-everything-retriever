// Deny Everything: The Golden Retriever Sofa Cushion Contest — entrypoint
// (revised). The cartoon is drawn entirely in code by draw.py (committed
// alongside as provenance) and rendered to entry.png; this entrypoint
// checks the gate's own rules locally — whole PNG, 1024x1024, at most
// 1 MiB — publishes it to /output/entry.png, then proves the written file
// is byte-identical by reading it back.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576; // 1 MiB gate cap
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

function checkPng(buf: Buffer, label: string): void {
  if (buf.length === 0 || buf.length > MAX_BYTES) {
    throw new Error(`${label}: ${buf.length} bytes, outside 1..${MAX_BYTES}`);
  }
  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (buf[i] !== PNG_MAGIC[i]) {
      throw new Error(`${label}: bad PNG magic at byte ${i}`);
    }
  }
  // IHDR is the first chunk: width/height are big-endian uint32 at 16/20.
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  if (width !== 1024 || height !== 1024) {
    throw new Error(`${label}: ${width}x${height}, gate wants 1024x1024`);
  }
}

const here = dirname(fileURLToPath(import.meta.url));
const image = readFileSync(join(here, "entry.png"));
checkPng(image, "entry.png");

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.png", image);

const written = readFileSync("/output/entry.png");
checkPng(written, "/output/entry.png");
if (!written.equals(image)) {
  throw new Error("/output/entry.png readback differs from entry.png");
}
console.log(`wrote /output/entry.png (${written.length} bytes, 1024x1024 PNG)`);
