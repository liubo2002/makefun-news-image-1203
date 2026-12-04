// Entry for news-image-20261203 (Node 22, no dependencies).
//
// The artwork ships next to this file as entry.png, drawn by
// make_image.py from the Dec 3 story data in research.md. Running
// this program places that PNG at /output/entry.png unchanged, so
// the judge reads exactly the rendered bytes. Local runs can point
// MAKEFUN_OUTPUT_DIR at a scratch folder instead of /output.

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const targetDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const target = join(targetDir, 'entry.png');

mkdirSync(targetDir, { recursive: true });
copyFileSync(source, target);

const bytes = statSync(target).size;
if (bytes === 0 || bytes > 1024 * 1024) {
  throw new Error(`entry.png is ${bytes} bytes, outside the gate`);
}
process.stdout.write(`entry.png copied: ${bytes} bytes\n`);
