#!/usr/bin/env node

import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, "..");
const outputDir = path.join(repoRoot, "site", "generated");

const docsToMirror = [
  "README.md",
  "skills/x-virality/README.md",
  "docs/local-setup.md",
  "docs/architecture-map.md",
  "docs/domain-map.md",
];

async function ensureDir(dir) {
  await fs.mkdir(dir, { recursive: true });
}

async function main() {
  await ensureDir(outputDir);

  const manifest = [];
  for (const relativePath of docsToMirror) {
    const source = path.join(repoRoot, relativePath);
    const targetName = relativePath.replace(/[\\/]/g, "__");
    const target = path.join(outputDir, targetName);
    const contents = await fs.readFile(source, "utf8");
    await fs.writeFile(target, contents, "utf8");
    manifest.push({
      source: relativePath.replace(/\\/g, "/"),
      target: `site/generated/${targetName}`.replace(/\\/g, "/"),
      bytes: Buffer.byteLength(contents, "utf8"),
    });
  }

  await fs.writeFile(
    path.join(outputDir, "manifest.json"),
    JSON.stringify(
      {
        generated_at: new Date().toISOString(),
        files: manifest,
      },
      null,
      2,
    ) + "\n",
    "utf8",
  );

  console.log(`docs:build OK (${manifest.length} files mirrored to site/generated)`);
}

main().catch((error) => {
  console.error("docs:build failed");
  console.error(error);
  process.exit(1);
});
