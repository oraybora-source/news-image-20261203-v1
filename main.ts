// Entry program for news-image-20261203: THE WORLD TODAY, 3 December 2026.
// Copies the front page this session drew (see generate.py, the program that
// drew it, and assets/, the three hero illustrations it composited) to
// /output/entry.png. Node 22, standard library only. A copy is deterministic:
// two runs write the same bytes. Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, openSync, readSync, closeSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);
const bytes = statSync(dst).size;
// The gate tells PNG from JPEG by its first bytes; refuse to hand over
// anything that is neither.
const fd = openSync(dst, "r");
const head = Buffer.alloc(8);
readSync(fd, head, 0, 8, 0);
closeSync(fd);
const isPng = head.equals(Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]));
const isJpeg = head[0] === 0xff && head[1] === 0xd8 && head[2] === 0xff;
if (!isPng && !isJpeg) {
  console.error("entry.png is neither a PNG nor a JPEG");
  process.exitCode = 1;
}
console.log(`entry.png copied to ${dst} (${bytes.toLocaleString("en-US")} bytes)`);
if (bytes > 1048576) {
  console.error("entry.png is over the 1 MiB gate limit");
  process.exitCode = 1;
}
