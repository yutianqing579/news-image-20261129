// Entry point for the make.fun news-image-20261129 submission.
//
// The front page itself is drawn ahead of time by build_image.py and
// committed to this repository as entry.png. At grading time this
// program simply copies that image to the required output location,
// $MAKEFUN_OUTPUT_DIR/entry.png (default /output), so both grading
// runs produce exactly the same bytes.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
