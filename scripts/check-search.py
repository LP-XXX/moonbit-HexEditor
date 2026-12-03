import os
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[1]
os.chdir(root)
mo = subprocess.check_output(["msgfmt", "-o", "-", "locale/search.zh.po"])
generated = "".join(f"\\x{byte:02x}" for byte in mo)
assert f'b"{generated}"' in Path("cmd/main/search_catalog.mbt").read_text()
subprocess.run(["moon", "build", "--target", "native", "cmd/main"], check=True)
exe = Path("_build/native/debug/build/cmd/main", "main.exe" if os.name == "nt" else "main")
fixture = Path("_build/round8-input.bin")
fixture.write_bytes(b"ABAA")

for pattern, expected in [
    ("B", ("Found 1 match:", "找到 1 处匹配")),
    ("A", ("Found 3 matches:", "找到 3 处匹配")),
    ("Z", ("Not found.", "Not found.")),
]:
    rows = []
    for lang, summary in zip(("en", "zh"), expected):
        output = subprocess.check_output(
            [exe, "search", "-a", fixture, pattern], env={**os.environ, "HEXEDITOR_LANG": lang}
        ).splitlines(keepends=True)
        assert output[1].decode("utf-8").rstrip() == summary
        print(pattern, lang, summary, *(line.decode().strip() for line in output if b" @ 0x" in line))
        rows.append(output[:1] + output[2:])
    assert rows[0] == rows[1], "Unexpected output difference beyond the summary"
