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


MAX_CHARS = 1000


def reference_dedupe(text):
    """Python mirror of the Node program's contract, for testing.

    Header verbatim and once, exact duplicate data rows removed keeping
    the first occurrence in original order, rows compared as whole
    lines, one trailing empty line ignored, CRLF normalised to LF, and
    every output line terminated by a newline. Keeping this mirror next
    to the entry means a contract change has to be made in two places,
    which is exactly the friction that catches an accidental drift.
    """
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()  # final newline terminates the last row
    if lines and lines[-1] in ("", "\r"):
        lines.pop()  # ignore a single trailing empty line
    clean = [line[:-1] if line.endswith("\r") else line for line in lines]
    if not clean:
        return ""
    seen, out = set(), [clean[0]]
    for row in clean[1:]:
        if row not in seen:
            seen.add(row)
            out.append(row)
    return "\n".join(out) + "\n"


def check_contract_cases():
    """Worked examples straight from the brief, header to trailing line."""
    cases = [
        # (input, expected) -- duplicates collapse to first occurrence.
        ("id,name\n1,ana\n2,bo\n1,ana\n", "id,name\n1,ana\n2,bo\n"),
        # Order is the order rows first appeared, never sorted.
        ("h\nb\na\nb\nc\na\n", "h\nb\na\nc\n"),
        # Whole-line comparison: near-duplicates are distinct rows.
        ("h\na,1\na, 1\na,1\n", "h\na,1\na, 1\n"),
        # Header only, with and without its terminating newline.
        ("id,name\n", "id,name\n"),
        ("id,name", "id,name\n"),
        # A single trailing empty line is ignored, not kept as a row.
        ("h\na\n\n", "h\na\n"),
        # CRLF input comes back LF-only, header included.
        ("h\r\na\r\na\r\n", "h\na\n"),
        # Empty input stays empty; no phantom header is invented.
        ("", ""),
        # An empty data row is a real row, deduplicated like any other.
        ("h\n\nx\n\n", "h\n\nx\n"),
        # A row equal to the header is data and is kept once.
        ("h\nh\nh\n", "h\nh\n"),
    ]
    for given, expected in cases:
        got = reference_dedupe(given)
        assert got == expected, (given, expected, got)


def check_node_program(entry):
    """Static guards on the Node text itself, beyond mere token presence.

    Each assertion pins one contract clause to the code that implements
    it, so deleting or reordering that code fails here first.
    """
    # Exactly one import, from the standard library only: no dependencies.
    assert entry.count("import") == 1 and "from'node:fs'" in entry
    assert "require(" not in entry and "console." not in entry
    # Reads the .in file once and writes the .out file once: single pass.
    assert entry.count("readFileSync(") == 1, "input must be read once"
    assert entry.count("writeFileSync(") == 1, "output must be written once"
    assert "`/input/${id}.in`" in entry and "`/output/${id}.out`" in entry
    assert "process.argv[2]" in entry, "id comes from argv when given"
    # Whole-line comparison: rows are never split into fields or sorted,
    # either of which would break exactness or first-occurrence order.
    assert ".sort(" not in entry and "split(',')" not in entry
    assert 'split(",")' not in entry and ".trim(" not in entry
    # Header handling: seeded into the output, loop starts after it.
    assert "out=lines.length?[clean(lines[0])]:[]" in entry
    assert "for(let i=1;" in entry, "data loop must skip the header"
    # Dedupe is one Set lookup per row, keyed on the whole cleaned row.
    assert "seen.add(row)" in entry and "if(seen.size>n)out.push(row)" in entry
    # Trailing-empty-line and CRLF handling must both stay in place.
    assert entry.count("lines.pop()") == 2
    assert "endsWith('\\r')" in entry
    # Every output line ends with a newline; empty input writes empty.
    assert "out.join('\\n')+'\\n'" in entry and ":''" in entry
    # Balanced delimiters: a truncated edit cannot slip through.
    for opening, closing in (("{", "}"), ("(", ")"), ("[", "]")):
        assert entry.count(opening) == entry.count(closing), (opening, closing)


def check_regressions():
    """Mutations that break the contract must fail the static guards."""
    mutations = [
        ENTRY.replace("for(let i=1;", "for(let i=0;"),  # header deduped too
        ENTRY.replace("seen.add(row)", "seen.add(row.trim())"),  # not exact
        ENTRY.replace("out.push(row)", "out.unshift(row)"),  # order reversed
        ENTRY.replace("from'node:fs'", "from'fs-extra'"),  # dependency
        ENTRY.replace("lines.pop(); // ignore", "void 0; // ignore"),  # trailing line
        ENTRY + "\nconsole.log(out);",  # stray output
    ]
    for mutated in mutations:
        assert mutated != ENTRY, "mutation did not change the entry"
        try:
            check_node_program(mutated)
        except AssertionError:
            continue
        raise AssertionError(f"static guards accepted a mutation: {mutated!r}")


def self_check(entry):
    assert 1 <= len(entry) <= MAX_CHARS, len(entry)
    assert "new Set" in entry and "/input/" in entry and "/output/" in entry
    assert "seen.size" in entry and "require(" not in entry
    assert entry.startswith("// main.mjs") and ".in" in entry and ".out" in entry
    check_contract_cases()
    check_node_program(entry)
    check_regressions()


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
