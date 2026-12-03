# HexEditor search summary reproduction

Use an x64 Visual Studio developer shell with the same MoonBit compiler pinned by the upstream CI, GNU msgfmt, and Python on PATH. Start in an empty directory.

```sh
git -c http.sslBackend=openssl clone --depth 1 --branch round8/search-plurals https://github.com/LP-XXX/moonbit-HexEditor.git hexeditor
moon -C hexeditor add LP-XXX/moonmo@0.1.0
python -X utf8 hexeditor/scripts/check-search.py
```

Tested December 3, 2026, with moonc `v0.10.20+65efd5b93`, moon `0.1.20261104`, MSVC 19.44.35219, and GNU gettext-tools 1.0. The three commands took 30.22, 8.17, and 7.96 seconds. The build downloaded `LP-XXX/moonmo@0.1.0` from the registry. Native tests passed 180 of 180.

| Needle in ABAA | Original summary | English summary | Chinese summary | Offsets |
| --- | --- | --- | --- | --- |
| B | Found 1 match(es): | Found 1 match: | 找到 1 处匹配 | 0x00000001 |
| A | Found 3 match(es): | Found 3 matches: | 找到 3 处匹配 | 0x00000000, 0x00000002, 0x00000003 |
| Z | Not found. | Not found. | Not found. | None |

All other output bytes, including offsets and colored hex dumps, matched across the three runs. The patch covers the native CLI search command. Set `HEXEDITOR_LANG=zh` for the Chinese summary. The default language is English.

Upstream commit: 981e211da63a58c837da803c9e3a4e66b9ef4ab3. Migration commit: 0dd4b280e85028792225650384027ba245def7fd. The migration has 51 insertions and 1 deletion after excluding the generated catalog.
