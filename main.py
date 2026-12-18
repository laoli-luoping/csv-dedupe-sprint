#!/usr/bin/env python3
"""Entry for the CSV Dedupe Sprint judged contest.

The entry text is a Node program main.mjs that reads a CSV file
from /input/<id>.in and writes the deduplicated CSV to
/output/<id>.out: header once unchanged, exact duplicate rows
removed keeping first occurrence, one trailing empty line
ignored, every output line newline-terminated.
"""
import os

ENTRY = """// CSV dedupe: header once, first occurrence of each row kept.
import { readFileSync, writeFileSync, readdirSync } from "node:fs";
import { join } from "node:path";

const inDir = process.env.MAKEFUN_INPUT_DIR || "/input";
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const name = readdirSync(inDir).find((f) => f.endsWith(".in"));
const text = readFileSync(join(inDir, name), "utf8");

const lines = text.split("\\n");
if (lines[lines.length - 1] === "") lines.pop();
const seen = new Set();
const kept = lines.length ? [lines[0].replace(/\\r$/, "")] : [];
for (let i = 1; i < lines.length; i++) {
  const row = lines[i].replace(/\\r$/, "");
  if (!seen.has(row)) {
    seen.add(row);
    kept.push(row);
  }
}
writeFileSync(join(outDir, name.replace(/\\.in$/, ".out")), kept.length ? kept.join("\\n") + "\\n" : "");
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
