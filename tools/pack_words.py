#!/usr/bin/env python3
"""Turns a plain word list into assets/words-packed.txt, and back again.

  python3 tools/pack_words.py unpack assets/words-packed.txt words.txt
  (edit words.txt: one lowercase word per line, 2-20 letters)
  python3 tools/pack_words.py pack words.txt assets/words-packed.txt

Words are sorted, and each one is stored as a capital for how many letters it
shares with the word before it (@ = 0, A = 1, B = 2...) plus the rest of it:
"coffee", "coffees", "cog" becomes "@coffeeFsBg".
"""
import re
import sys


def pack(words):
    out, prev = [], ""
    for w in sorted(set(words)):
        n = 0
        while n < min(len(prev), len(w)) and prev[n] == w[n]:
            n += 1
        out.append(chr(64 + n) + w[n:])
        prev = w
    return "".join(out)


def unpack(text):
    out, prev = [], ""
    for shared, rest in re.findall(r"([@-T])([a-z]*)", text):
        prev = prev[:ord(shared) - 64] + rest
        out.append(prev)
    return out


if __name__ == "__main__":
    mode, src, dst = sys.argv[1:]
    text = open(src, encoding="ascii").read()
    if mode == "pack":
        words = text.split()
        bad = [w for w in words if not re.fullmatch("[a-z]{2,20}", w)]
        if bad:
            sys.exit(f"not usable words: {bad[:10]}")
        result = pack(words)
        assert unpack(result) == sorted(set(words))
    else:
        result = "\n".join(unpack(text)) + "\n"
    open(dst, "w", encoding="ascii").write(result)
