#!/usr/bin/env python3
"""Two-pass assembler for the Nand2Tetris Hack computer. Python 3, standard library only."""
import sys
from pathlib import Path

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for i in range(16):
    PREDEFINED[f"R{i}"] = i

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111",
}
JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}
COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}

def clean_source(path):
    lines = []
    for original_no, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        line = raw.split("//", 1)[0].strip()
        if line:
            lines.append((original_no, line))
    return lines

def assemble(path):
    source = clean_source(path)
    symbols = dict(PREDEFINED)
    rom = 0

    # Pass 1: collect labels.
    for line_no, line in source:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1].strip()
            if not label or any(ch.isspace() for ch in label):
                raise ValueError(f"Line {line_no}: invalid label {line}")
            if label in symbols:
                raise ValueError(f"Line {line_no}: duplicate or reserved label {label}")
            symbols[label] = rom
        else:
            rom += 1

    # Pass 2: encode instructions and allocate variables.
    next_var = 16
    machine = []
    for line_no, line in source:
        if line.startswith("(") and line.endswith(")"):
            continue
        try:
            if line.startswith("@"):
                token = line[1:].strip()
                if not token:
                    raise ValueError("empty A-instruction")
                if token.isdigit():
                    value = int(token)
                else:
                    if token not in symbols:
                        symbols[token] = next_var
                        next_var += 1
                    value = symbols[token]
                if not 0 <= value <= 32767:
                    raise ValueError("A-instruction value must be between 0 and 32767")
                machine.append(f"{value:016b}")
            else:
                # C-instruction: dest=comp;jump (either part may be absent).
                if line.count("=") > 1 or line.count(";") > 1:
                    raise ValueError("malformed C-instruction")
                dest_part, rest = (line.split("=", 1) if "=" in line else ("", line))
                comp_part, jump_part = (rest.split(";", 1) if ";" in rest else (rest, ""))
                dest_part, comp_part, jump_part = dest_part.strip(), comp_part.strip(), jump_part.strip()
                if comp_part not in COMP:
                    raise ValueError(f"unknown comp field '{comp_part}'")
                if dest_part not in DEST:
                    raise ValueError(f"unknown dest field '{dest_part}'")
                if jump_part not in JUMP:
                    raise ValueError(f"unknown jump field '{jump_part}'")
                machine.append("111" + COMP[comp_part] + DEST[dest_part] + JUMP[jump_part])
        except Exception as exc:
            raise ValueError(f"Line {line_no}: {line} ({exc})") from exc

    return machine, symbols

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 assembler.py input.asm")
        raise SystemExit(2)
    source = Path(sys.argv[1])
    try:
        machine, symbols = assemble(source)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(1)
    out = source.with_suffix(".hack")
    out.write_text("\n".join(machine) + "\n", encoding="utf-8")
    # K=90, and 90 mod 3 = 0: save labels and variables with their addresses.
    with Path("symbols.txt").open("w", encoding="utf-8") as f:
        for name, address in sorted(symbols.items(), key=lambda item: (item[1], item[0])):
            if name not in PREDEFINED or name in ("SCREEN", "KBD"):
                f.write(f"{name} {address}\n")
    print(f"Assembled {source} -> {out} ({len(machine)} instructions)")
    print("Wrote symbols.txt")

if __name__ == "__main__":
    main()
