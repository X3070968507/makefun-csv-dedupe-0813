"""Write a fast Node CSV dedupe program, main.mjs (max 1000 characters)."""

ENTRY = r'''import{readFileSync,writeFileSync}from'node:fs';
const id=process.argv[2];
const lines=readFileSync(`/input/${id}.in`,'utf8').split('\n');
if(lines.at(-1)==='')lines.pop();
const seen=new Set(),out=[lines[0]];
for(const row of lines.slice(1))if(!seen.has(row)){seen.add(row);out.push(row);}
writeFileSync(`/output/${id}.out`,out.join('\n')+'\n');'''


def self_check(entry):
    assert 1 <= len(entry) <= 1000, len(entry)
    assert "new Set" in entry and "/input/" in entry and "/output/" in entry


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
