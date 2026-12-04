#!/usr/bin/env python3
import sys
from pathlib import Path

path = Path(__file__).with_name("launch-options.txt")


def token(s):
	b = s.encode()
	h = 0x31415926 ^ len(b)
	for i in range(0, len(b) // 4 * 4, 4):
		k = int.from_bytes(b[i : i + 4], "little") * 0x5BD1E995 & 0xFFFFFFFF
		h = (h * 0x5BD1E995 & 0xFFFFFFFF) ^ ((k >> 24 ^ k) * 0x5BD1E995 & 0xFFFFFFFF)
	if len(b) % 4:
		h = (h ^ int.from_bytes(b[len(b) // 4 * 4 :], "little")) * 0x5BD1E995 & 0xFFFFFFFF
	h = (h >> 13 ^ h) * 0x5BD1E995 & 0xFFFFFFFF
	return h >> 15 ^ h


names = sys.argv[1:]
if not names:
	sys.exit("usage: add-launch-option.py <name> [<name> ...]")

lines = [line.strip() for line in (path.read_text(encoding="utf-8").splitlines() if path.exists() else []) if line.strip()]
existing = {line.split(",", 1)[0].strip() for line in lines}

for name in names:
	h = token(name)
	if name not in existing:
		lines.append(f"{name}, {h}")
		existing.add(name)

path.write_text("\n".join(sorted(lines, key=str.upper)) + "\n", encoding="utf-8")
