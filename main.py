import os

ENTRY = r"""// Whole-line rows: quoted commas need no field parsing.
import {readFileSync, writeFileSync, readdirSync} from 'node:fs';
const id = process.argv[2] || readdirSync('/input')[0].slice(0, -3);
const text = readFileSync(`/input/${id}.in`, 'utf8');
const seen = new Set, out = [];
// One indexOf pass, one slice per row, no split() array. Ending
// at text.length ignores one trailing empty line; interior
// empty lines dedupe too.
for (let start = 0; start < text.length;) {
  let end=text.indexOf('\n',start);
  if(end<0)end=text.length; // last row may lack '\n'
  const stop=text.charCodeAt(end-1)===13?end-1:end;
  const row=text.slice(start,stop); // CRLF in, LF out
  // Header is row one: seeding `seen` prints it once and drops
  // later copies. size grows only for new rows, so one Set
  // lookup keeps first occurrences in original order.
  if(seen.size!==seen.add(row).size)out.push(row);
  start=end+1;
}
writeFileSync(`/output/${id}.out`, out.length?out.join('\n')+'\n':'');
"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
