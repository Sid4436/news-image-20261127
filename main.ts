// news-image-20261127: the world's news of Friday 27 November 2026 in one picture.
// entry.png is drawn ahead of time by render.py (Pillow, fixed fonts, no randomness);
// this program copies it to /output so both grader runs write identical bytes.
import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const src = fileURLToPath(new URL('./entry.png', import.meta.url));
// Sanity check before copying: a PNG signature and the 1 MiB limit from the rules.
const bytes = readFileSync(src);
const PNG_SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!PNG_SIG.every((b, i) => bytes[i] === b)) throw new Error('entry.png is not a PNG');
if (bytes.length > 1048576) throw new Error('entry.png is over 1 MiB');

// MAKEFUN_OUTPUT_DIR stands in for /output when run outside the grader's container.
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, 'entry.png'));
