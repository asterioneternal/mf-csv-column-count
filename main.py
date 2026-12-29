"""Count CSV fields per line using the brief's scanner.

A comma outside double-quoted sections ends a field; a double-quote toggles
quoting, except a doubled double-quote inside quotes is one literal quote.
Field count = 1 + number of outside-quote commas (an empty line has one field).
Lines end at LF only and the flag resets at the start of every line.

The file is processed as UTF-8 bytes: ASCII ',' and '"' never occur inside
multi-byte UTF-8 sequences, so byte scanning is exact and no decode is needed.
"""
import gc
import os

Q = b'"'
QQ = b'""'
C = b','


def count_fields(line):
    if Q not in line:
        return line.count(C) + 1
    p = line.split(Q)
    if QQ not in line:
        # Every double-quote stands alone, so each one toggles the flag:
        # pieces at even split indexes sit outside quotes.
        return sum(s.count(C) for s in p[0::2]) + 1
    n = len(p)
    cnt = 0
    inside = False
    i = 0
    while i < n:
        if inside:
            if i + 2 < n and p[i + 1] == b'':
                i += 2
                continue
            inside = False
            i += 1
        else:
            cnt += p[i].count(C)
            inside = True
            i += 1
    return cnt + 1


def run():
    src = "/input"
    fid = sorted(f for f in os.listdir(src) if f.endswith(".in"))[0]
    with open(os.path.join(src, fid), "rb") as fh:
        data = fh.read()
    if data.endswith(b"\n"):
        data = data[:-1]
    lines = data.split(b"\n")
    dig = [b"%d\n" % i for i in range(70002)]
    out = b"".join(map(dig.__getitem__, map(count_fields, lines)))
    with open(os.path.join("/output", fid[:-3] + ".out"), "wb") as fh:
        fh.write(out)


if __name__ == "__main__":
    run()
