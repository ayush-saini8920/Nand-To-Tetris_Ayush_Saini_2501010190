from pathlib import Path
from assembler import assemble

def test_basic_and_symbols():
    p = Path("tests/sample.asm")
    p.write_text("// comment\n@2\nD=A\n(LOOP)\n@LOOP\n0;JMP\n@counter\nM=1\n")
    machine, symbols = assemble(p)
    assert machine == [
        "0000000000000010",
        "1110110000010000",
        "0000000000000010",
        "1110101010000111",
        "0000000000010000",
        "1110111111001000",
    ]
    assert symbols["LOOP"] == 2
    assert symbols["counter"] == 16
    p.unlink()

if __name__ == "__main__":
    test_basic_and_symbols()
    print("Assembler basic test passed.")
