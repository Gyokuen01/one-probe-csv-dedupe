import os

ENTRY = r'''// main.mjs - one read, one pass, one write: fastest CSV dedupe.
import{readFileSync,writeFileSync,readdirSync}from"node:fs";
const id=process.argv[2]??
  readdirSync("/input").find(f=>f.endsWith(".in"))?.slice(0,-3);
if(!id)throw new Error("usage: node main.mjs <id>");
// latin1 is bytes 1:1: whole lines compare byte-exact, no decode cost.
const text=readFileSync(`/input/${id}.in`,"latin1"),seen=new Set,kept=[];
// indexOf scan: no split array, no field parsing. Row one is the
// header; seeding it in `seen` prints it once. A trailing newline
// ends the scan (empty last line ignored); an unterminated row counts.
for(let s=0;s<text.length;){
  let e=text.indexOf("\n",s); if(e<0)e=text.length;
  const row=text.slice(s,e), n=seen.size;
  seen.add(row); // one hash probe: the set grows only if row is new
  if(seen.size!==n)kept.push(row); // first occurrence, original order
  s=e+1;
}
writeFileSync(`/output/${id}.out`,kept.length?kept.join("\n")+"\n":"","latin1");
'''

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(ENTRY)
