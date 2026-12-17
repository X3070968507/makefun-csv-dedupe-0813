"""Write a fast Node CSV dedupe program, main.mjs (max 1000 characters)."""

ENTRY = r'''import{readFileSync,writeFileSync}from'node:fs';
const id=process.argv[2];
const lines=readFileSync(`/input/${id}.in`,'utf8').split('\n');
if(lines.at(-1)==='')lines.pop();
if(lines.at(-1)===''||lines.at(-1)==='\r')lines.pop();
const clean=s=>s.endsWith('\r')?s.slice(0,-1):s;
const seen=new Set(),out=lines.length?[clean(lines[0])]:[];
for(let i=1;i<lines.length;i++){
  const row=clean(lines[i]),n=seen.size;
  seen.add(row);
  if(seen.size>n)out.push(row);
}
writeFileSync(`/output/${id}.out`,out.length?out.join('\n')+'\n':'');'''


def self_check(entry):
    assert 1 <= len(entry) <= 1000, len(entry)
    assert "new Set" in entry and "/input/" in entry and "/output/" in entry
    assert "seen.size" in entry and "require(" not in entry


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
