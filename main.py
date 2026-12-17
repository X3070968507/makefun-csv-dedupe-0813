"""Write a fast Node CSV dedupe program, main.mjs (max 1000 characters)."""

ENTRY = r'''// main.mjs — single-pass CSV dedupe: header verbatim, first occurrence wins.
import{readFileSync,writeFileSync,readdirSync}from'node:fs';
const id=process.argv[2]??readdirSync('/input').find(f=>f.endsWith('.in'))?.slice(0,-3);
const lines=readFileSync(`/input/${id}.in`,'utf8').split('\n');
if(lines.at(-1)==='')lines.pop(); // final newline ends the last row, it is not one
if(lines.at(-1)===''||lines.at(-1)==='\r')lines.pop(); // ignore one trailing empty line
const clean=s=>s.endsWith('\r')?s.slice(0,-1):s; // CRLF in, LF out
const seen=new Set(),out=lines.length?[clean(lines[0])]:[]; // header, unchanged
for(let i=1;i<lines.length;i++){
  const row=clean(lines[i]),n=seen.size;
  seen.add(row); // one hash lookup: size grows only for a row never seen
  if(seen.size>n)out.push(row); // keep first occurrence, original order
}
writeFileSync(`/output/${id}.out`,out.length?out.join('\n')+'\n':'');'''


def self_check(entry):
    assert 1 <= len(entry) <= 1000, len(entry)
    assert "new Set" in entry and "/input/" in entry and "/output/" in entry
    assert "seen.size" in entry and "require(" not in entry
    assert entry.startswith("// main.mjs") and ".in" in entry and ".out" in entry


def main():
    self_check(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
