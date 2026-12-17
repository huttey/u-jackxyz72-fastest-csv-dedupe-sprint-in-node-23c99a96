#!/usr/bin/env python3
"""Write the judged entry text: one short Node program, main.mjs."""
import os
import sys

ENTRY = """// CSV dedupe: one read/pass/join/write, no deps.
import{readFileSync,writeFileSync,readdirSync}from"node:fs";
// any <id>: argv, else the .in file in /input
const id=process.argv[2]??readdirSync("/input").find(f=>f.endsWith(".in"))?.slice(0,-3);
const lines=readFileSync(`/input/${id}.in`,"utf8").split(/\\r?\\n/);
if(lines.at(-1)==="")lines.pop(); // newline artifact
if(lines.at(-1)==="")lines.pop(); // ignore one trailing empty line
const seen=new Set(),out=[];
// Header seeds Set (once, even if repeated); size grows on
// first sight only: one O(1) lookup/row, keep order, drop dupes.
for(const line of lines){const n=seen.size;seen.add(line);if(seen.size>n)out.push(line)}
writeFileSync(`/output/${id}.out`,out.length?out.join("\\n")+"\\n":"");
"""


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
