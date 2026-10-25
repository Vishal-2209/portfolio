"""Retarget the portfolio resume PDF: PGPulse -> Stayora.

Replaces every PGPulse/PG reference while keeping the document's content volume
identical (same page count, no reflow): glyph-level patches where the character
count matches, block regeneration where it doesn't, and cumulative x-shifts for
every item that follows a change on the same line.

Run:
    python scripts/retarget_resume.py            # dry run (prints the plan)
    python scripts/retarget_resume.py --apply    # write the PDF
"""

import argparse
import re
import shutil
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, FloatObject, NameObject, TextStringObject

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "static" / "Vishal_Aidasani_Resume.pdf"
BACKUP = Path.home() / "AppData/Local/Temp/opencode/Vishal_Aidasani_Resume.original.pdf"

IDENT = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
LINE_TOL = 0.75          # page-space y tolerance for "same line"
SEGMENT_GAP = 15.0       # local-x gap that starts a new column segment
JUSTIFIED_RATIO = 1.25   # space wider than this x natural => justified line

# ---------------------------------------------------------------- matrix utils

def mmul(m1, m2):
    a1, b1, c1, d1, e1, f1 = m1
    a2, b2, c2, d2, e2, f2 = m2
    return (
        a1 * a2 + b1 * c2, a1 * b2 + b1 * d2,
        c1 * a2 + d1 * c2, c1 * b2 + d1 * d2,
        e1 * a2 + f1 * c2 + e2, e1 * b2 + f1 * d2 + f2,
    )


def map_pt(m, x, y):
    a, b, c, d, e, f = m
    return (a * x + c * y + e, b * x + d * y + f)


def fmt(v: float) -> str:
    s = f"{v:.6f}".rstrip("0").rstrip(".")
    return s if s not in ("", "-0") else "0"


# ---------------------------------------------------------------- font tables

def parse_tounicode(data: bytes) -> dict:
    text = data.decode("latin-1", "replace")
    table: dict = {}
    for block in re.findall(r"beginbfchar(.*?)endbfchar", text, re.S):
        for src, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block):
            table[int(src, 16)] = "".join(chr(int(dst[i:i + 4], 16)) for i in range(0, len(dst), 4))
    for block in re.findall(r"beginbfrange(.*?)endbfrange", text, re.S):
        for lo, hi, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", block):
            s, e, b = int(lo, 16), int(hi, 16), int(dst, 16)
            for i in range(e - s + 1):
                table[s + i] = chr(b + i)
    return table


def parse_widths(fobj) -> dict:
    """ /W forms:  c w | c1 c2 w | c1 c2 [w...] | c [w...] """
    desc = fobj["/DescendantFonts"][0].get_object()
    arr = list(desc.get("/W", []))
    w: dict = {}
    i = 0
    while i < len(arr):
        if isinstance(arr[i], list):
            i += 1
            continue
        c1 = int(arr[i])
        nxt = arr[i + 1]
        if isinstance(nxt, list):
            for k, val in enumerate(nxt):
                w[c1 + k] = float(val)
            i += 2
        else:
            c2, val = int(nxt), arr[i + 2]
            if isinstance(val, list):
                for k, v in enumerate(val):
                    w[c1 + k] = float(v)
            else:
                for c in range(c1, c2 + 1):
                    w[c] = float(val)
            i += 3
    return w


# ---------------------------------------------------------------- tokenizer

def tokenize(raw: bytes):
    tokens = []
    i, n = 0, len(raw)
    while i < n:
        c = raw[i:i + 1]
        if c in b" \t\r\n":
            i += 1
            continue
        if raw[i:i + 2] == b"<<":
            tokens.append(("op", "<<", i, i + 2)); i += 2; continue
        if c == b"/":
            j = i + 1
            while j < n and raw[j:j + 1] not in b" \t\r\n[]<>(){}/%":
                j += 1
            tokens.append(("name", raw[i:j].decode("latin-1"), i, j)); i = j; continue
        if c == b"<":
            j = raw.find(b">", i)
            hx = re.sub(rb"\s", b"", raw[i + 1:j])
            if len(hx) % 2 or re.fullmatch(rb"[0-9A-Fa-f]*", hx) is None:
                raise ValueError(f"bad hex string at {i}: {raw[i:j + 1]!r}")
            tokens.append(("str", bytes.fromhex(hx.decode("latin-1")), i, j + 1)); i = j + 1; continue
        if c == b"(":
            depth, j, buf = 0, i, bytearray()
            while j < n:
                ch = raw[j:j + 1]
                if ch == b"\\":
                    j += 1
                    esc = {b"n": b"\n", b"r": b"\r", b"t": b"\t", b"(": b"(", b")": b")", b"\\": b"\\"}
                    buf += esc.get(raw[j:j + 1], raw[j:j + 1])
                elif ch == b"(":
                    depth += 1
                    if depth > 1:
                        buf += ch
                elif ch == b")":
                    depth -= 1
                    if depth == 0:
                        break
                    buf += ch
                else:
                    if depth:
                        buf += ch
                j += 1
            tokens.append(("str", bytes(buf), i, j + 1)); i = j + 1; continue
        j = i
        while j < n and raw[j:j + 1] not in b" \t\r\n[]<>(){}/%":
            j += 1
        if j == i:
            i += 1
            continue
        tokens.append(("op", raw[i:j].decode("latin-1"), i, j)); i = j
    return tokens


# ---------------------------------------------------------------- stream walk

class Walker:
    def __init__(self, raw: bytes, fonts: dict):
        self.raw = raw
        self.tokens = tokenize(raw)
        self.fonts = fonts
        self.blocks: list[dict] = []
        self.glyphs: list[dict] = []
        self._reset()

    def _reset(self):
        self.ctm = IDENT
        self.ctm_stack = []
        self.in_text = False
        self.tm = IDENT
        self.cur = (0.0, 0.0)
        self.font = None
        self.size = 1.0
        self.pending_td = None
        self.bt_tok = None
        self.block_open = False

    def run(self):
        t = self.tokens
        for idx, (kind, val, s, e) in enumerate(t):
            if kind != "op":
                continue
            if val == "q":
                self.ctm_stack.append(self.ctm)
            elif val == "Q":
                if self.ctm_stack:
                    self.ctm = self.ctm_stack.pop()
            elif val == "cm":
                nums = [float(t[idx - k][1]) for k in range(1, 7)][::-1]
                self.ctm = mmul(tuple(nums), self.ctm)
            elif val == "BT":
                self.in_text = True
                self.tm = IDENT
                self.cur = (0.0, 0.0)
                self.pending_td = None
                self.bt_tok = idx
                self.block_open = True
            elif val == "ET":
                self.in_text = False
                self.block_open = False
            elif val == "Tf" and self.in_text:
                self.font = t[idx - 2][1]
                self.size = float(t[idx - 1][1])
            elif val == "Tm" and self.in_text:
                nums = [float(t[idx - k][1]) for k in range(1, 7)][::-1]
                self.tm = tuple(nums)
                self.cur = (nums[4], nums[5])
            elif val == "Td" and self.in_text:
                dx, dy = float(t[idx - 2][1]), float(t[idx - 1][1])
                self.cur = (self.cur[0] + dx, self.cur[1] + dy)
                # byte range covering "dx dy Td" so a patch rewrites the whole op
                self.pending_td = (t[idx - 2][2], t[idx][3], dx, dy)
            elif val in ("Tj", "'", '"') and self.in_text and idx > 0:
                st = t[idx - 1]
                if st[0] != "str":
                    continue
                data = st[1]
                table = self.fonts[self.font]["map"]
                text = "".join(table.get((data[i] << 8) | data[i + 1], "\ufffd")
                               for i in range(0, len(data) - 1, 2))
                g = {
                    "font": self.font, "size": self.size, "text": text, "data": data,
                    "s": st[2], "e": st[3],
                    "lx": self.cur[0], "ly": self.cur[1],
                    "tm": self.tm, "ctm": self.ctm,
                    "td": self.pending_td, "bt_tok": self.bt_tok,
                }
                px, py = map_pt(self.ctm, *self.cur)
                g["px"], g["py"] = px, py
                self.glyphs.append(g)
                self.pending_td = None

        # attach BT..ET byte ranges
        open_at = {}
        for g in self.glyphs:
            tok = g["bt_tok"]
            if tok is None:
                continue
            open_at.setdefault(tok, []).append(g)
        bt_end = {}
        for idx, (kind, val, s, e) in enumerate(self.tokens):
            if kind == "op" and val == "ET":
                bt_end[idx] = e
        for tok, gs in open_at.items():
            end = None
            for j in range(tok + 1, len(self.tokens)):
                if self.tokens[j][0] == "op" and self.tokens[j][1] == "ET":
                    end = self.tokens[j][3]
                    break
            if end is None:
                end = self.tokens[tok][3]
            for g in gs:
                g["bt_s"] = self.tokens[tok][2]
                g["bt_e"] = end
        return self.glyphs

    def blocks_list(self):
        """Group glyphs that share a BT..ET block."""
        order: dict = {}
        for g in self.glyphs:
            key = (g.get("bt_s"), g.get("bt_e"))
            order.setdefault(key, []).append(g)
        out = []
        for (bs, be), gs in order.items():
            first = gs[0]
            out.append({
                "bt_s": bs, "bt_e": be, "glyphs": gs,
                "text": "".join(g["text"] for g in gs),
                "font": first["font"], "size": first["size"],
                "tm": first["tm"], "ctm": first["ctm"],
                "x": first["lx"], "y": first["ly"],
                "px": first["px"], "py": first["py"],
                "td": first["td"],
            })
        out.sort(key=lambda b: (b["bt_s"] if b["bt_s"] is not None else 0))
        return out


# ---------------------------------------------------------------- main logic

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="write the modified PDF")
    args = ap.parse_args()

    reader = PdfReader(str(PDF))
    page = reader.pages[0]
    fonts_raw = page["/Resources"]["/Font"]
    fonts = {}
    for name, fobj in fonts_raw.items():
        tmap = parse_tounicode(fobj["/ToUnicode"].get_data())
        fonts[str(name)] = {
            "map": tmap,
            "rev": {ch: c for c, ch in sorted(tmap.items())},
            "w": parse_widths(fobj),
            "base": str(fobj["/BaseFont"]),
        }

    def code(font, ch):
        c = fonts[font]["rev"].get(ch)
        if c is None:
            raise KeyError(f"{ch!r} not in {font} ({fonts[font]['base']})")
        return c

    def width(font, text, size):
        return sum(fonts[font]["w"].get(code(font, ch), 1000.0) for ch in text) / 1000.0 * size

    contents = page.get_contents()
    if isinstance(contents, list) or contents.__class__.__name__ == "ArrayObject":
        raw = b"\n".join(strm.get_data() for strm in contents)
    else:
        raw = contents.get_data()

    wlk = Walker(raw, fonts)
    glyphs = wlk.run()
    blocks = wlk.blocks_list()

    edits: list[tuple[int, int, bytes]] = []   # byte replacements in the content stream

    def patch_bytes(s, e, new: bytes):
        edits.append((s, e, new))

    # ---- locate the three targets -------------------------------------------------
    def find_block(text, font):
        hits = [b for b in blocks if b["text"] == text and b["font"] == font]
        if len(hits) != 1:
            raise SystemExit(f"expected exactly 1 block {text!r}/{font}, got {len(hits)}")
        return hits[0]

    summary = find_block("PGPulse", "/F5")
    title = find_block("PGPulse", "/F4")
    multi = find_block("Multi-tenant", "/F4")
    pg = find_block("PG", "/F4")
    url = find_block("pgpulse.va7.dev", "/F9")

    plan: list[str] = []

    # ---- line assembly ------------------------------------------------------------
    def line_of(block):
        return [b for b in blocks
                if b["ctm"] == block["ctm"] and abs(b["py"] - block["py"]) < LINE_TOL]

    def segment_of(block, line):
        """column segment containing `block` (split at big local-x gaps)"""
        items = sorted(line, key=lambda b: b["x"])
        # find contiguous run around the block, breaking at gaps > SEGMENT_GAP
        idx = items.index(block)
        lo = idx
        while lo > 0 and items[lo]["x"] - (items[lo - 1]["x"] + width(
                items[lo - 1]["font"], items[lo - 1]["text"], items[lo - 1]["size"])) < SEGMENT_GAP:
            lo -= 1
        hi = idx
        while hi + 1 < len(items) and items[hi + 1]["x"] - (items[hi]["x"] + width(
                items[hi]["font"], items[hi]["text"], items[hi]["size"])) < SEGMENT_GAP:
            hi += 1
        return items[lo:hi + 1]

    def w_of(block, text=None):
        return width(block["font"], text if text is not None else block["text"], block["size"])

    def is_space(block):
        return block["text"].strip() == ""

    # ---- edits for a line: apply target replacements, then re-flow -----------------
    def relayout(items, targets, distribute: bool) -> dict:
        """targets: list[(block, width_delta)] -> id(block) -> new local x"""
        first_idx = {}
        for b, _ in targets:
            first_idx[id(b)] = next(i for i, x in enumerate(items) if x is b)
        tidx = {id(b): d for b, d in targets}
        cum = 0.0
        new_x: dict = {}
        for it in items:
            new_x[id(it)] = it["x"] + cum
            cum += tidx.get(id(it), 0.0)
        n_spaces = 0
        if distribute and targets and cum:
            # Re-justify: spread the deficit (-cum) over every space that sits
            # BEFORE the last word, so the line keeps both its left and its
            # right edge.  Trailing spaces are excluded - they don't affect
            # where the last word ends.
            last_word = max(i for i, it in enumerate(items) if not is_space(it))
            S = sum(1 for i in range(last_word) if is_space(items[i]))
            n_spaces = S
            if S:
                for i, it in enumerate(items):
                    before = sum(1 for s in range(i) if is_space(items[s]))
                    new_x[id(it)] += (-cum) * min(before, S) / S
        plan.append(f"   line delta: {cum:+.3f} pt  "
                    f"(re-justified over {n_spaces} spaces)")
        return new_x

    def patch_x(item, new_x_val):
        td = item["td"]
        if td is None:
            raise SystemExit(f"block {item['text']!r} has no Td to reposition")
        dx_new = new_x_val - item["tm"][4]
        dx_old = item["x"] - item["tm"][4]
        if abs(dx_new - dx_old) < 1e-6:
            return
        patch_bytes(td[0], td[1], f"{fmt(dx_new)} {fmt(td[3])} Td".encode("latin-1"))
        plan.append(f"    move  {item['text'][:34]!r:<36} x {item['x']:8.3f} -> {new_x_val:8.3f} "
                    f"(delta {dx_new - dx_old:+.3f})")

    def justify_check(items) -> bool:
        ratios = []
        for i, it in enumerate(items[:-1]):
            if it["text"] == " ":
                natural = w_of(it)
                actual = items[i + 1]["x"] - it["x"]
                if natural > 0:
                    ratios.append(actual / natural)
        return bool(ratios) and max(ratios) > JUSTIFIED_RATIO

    def old_actual(items, block):
        """Width as the stream really lays it out (items are contiguous).

        /W widths ignore the kerning baked into the original Td values, so a
        replacement block must be measured against the live spacing, not /W.
        """
        i = next(i for i, x in enumerate(items) if x is block)
        return items[i + 1]["x"] - block["x"] if i + 1 < len(items) else w_of(block)

    def block_replace(block, new_text, new_x_val, pre=b"", post=b""):
        """Regenerate the whole BT..ET block for new_text at new_x_val."""
        font, size, tm = block["font"], block["size"], block["tm"]
        lines = [b"BT", f"{font} {fmt(size)} Tf".encode("latin-1")]
        lines.append((" ".join(fmt(v) for v in tm) + " Tm").encode("latin-1"))
        td = block["td"]
        dx = new_x_val - tm[4]
        dy = td[3] if td else -10.0
        lines.append(f"{fmt(dx)} {fmt(dy)} Td".encode("latin-1"))
        prev = None
        for i, ch in enumerate(new_text):
            c = code(font, ch)
            if i:
                adv = fonts[font]["w"].get(prev, 1000.0) / 1000.0 * size
                lines.append(f"{fmt(adv)} 0 Td".encode("latin-1"))
            lines.append(f"<{c:04X}> Tj".encode("latin-1"))
            prev = c
        lines.append(b"ET")
        patch_bytes(block["bt_s"], block["bt_e"], pre + b"\n".join(lines) + post)
        plan.append(f"    block {block['text']!r} -> {new_text!r}  [{font}] regenerated "
                    f"({len(block['glyphs'])} -> {len(new_text)} glyphs)  x={fmt(new_x_val)}")

    def width_mixed(font, text, size, fallback):
        total = 0.0
        for ch in text:
            f = font if ch in fonts[font]["rev"] else fallback
            total += fonts[f]["w"].get(code(f, ch), 1000.0)
        return total / 1000.0 * size

    # =========================== 1. SUMMARY LINE =================================
    plan.append("1) SUMMARY line  (F5)")
    line1 = line_of(summary)
    seg1 = segment_of(summary, line1)
    just1 = justify_check(seg1)
    plan.append(f"   segment: {len(seg1)} items, justified={just1}")
    plan.append(f"   items: {[b['text'] for b in seg1]}")
    d_sum = w_of(summary, "Stayora") - old_actual(seg1, summary)
    nx1 = relayout(seg1, [(summary, d_sum)], just1)
    # the block is regenerated, so its own Td carries the new x - don't patch it twice
    block_replace(summary, "Stayora", nx1[id(summary)])
    for it in seg1:
        if it is summary:
            continue
        patch_x(it, nx1[id(it)])

    # =========================== 2+3. TITLE LINE (incl. URL) ======================
    plan.append("2) PROJECT TITLE line  (F4 slots + F9 URL)")
    line2 = line_of(title)
    seg2 = segment_of(title, line2)
    just2 = justify_check(seg2)
    plan.append(f"   segment: {len(seg2)} items, justified={just2}")
    plan.append(f"   items: {[b['text'] for b in seg2]}")

    # wording: "PGPulse : Multi-tenant PG Management System" ->
    #          "Stayora : Smart Housing Management System"
    # every changed slot is regenerated, so all deltas come from live spacing
    d_title = w_of(title, "Stayora") - old_actual(seg2, title)
    d_multi = w_of(multi, "Smart") - old_actual(seg2, multi)
    d_pg = w_of(pg, "Housing") - old_actual(seg2, pg)
    d_url = width_mixed(url["font"], "stayora.va7.dev", url["size"], "/F8") - old_actual(seg2, url)

    nx2 = relayout(seg2, [(title, d_title), (multi, d_multi), (pg, d_pg), (url, d_url)], just2)

    block_replace(title, "Stayora", nx2[id(title)])
    block_replace(multi, "Smart", nx2[id(multi)])
    block_replace(pg, "Housing", nx2[id(pg)])

    # URL: F9 (Calibri-BoldItalic) has no 't'/'y' -> borrow them from F8 with
    # synthetic bold (fill+stroke), everything else stays in F9.
    plan.append("3) URL block  (F9 lacks 't'/'y' -> F8 + Tr 2 synthetic bold)")
    font, size, tm = url["font"], url["size"], url["tm"]
    new_text = "stayora.va7.dev"
    F8 = "/F8"
    lines = [b"q", b"0.45 w", b"BT", f"{font} {fmt(size)} Tf".encode("latin-1"),
             (" ".join(fmt(v) for v in tm) + " Tm").encode("latin-1")]
    lines.append(f"{fmt(nx2[id(url)] - tm[4])} {fmt(url['td'][3])} Td".encode("latin-1"))
    prev_f, prev_c = None, None
    for i, ch in enumerate(new_text):
        use_f8 = ch not in fonts[font]["rev"]
        f = F8 if use_f8 else font
        c = code(f, ch)
        if i:
            adv = fonts[prev_f]["w"].get(prev_c, 1000.0) / 1000.0 * size
            lines.append(f"{fmt(adv)} 0 Td".encode("latin-1"))
        if use_f8:
            lines.append(f"{f} {fmt(size)} Tf".encode("latin-1"))
            lines.append(b"2 Tr")
        lines.append(f"<{c:04X}> Tj".encode("latin-1"))
        if use_f8:
            lines.append(f"{font} {fmt(size)} Tf".encode("latin-1"))
            lines.append(b"0 Tr")
        prev_f, prev_c = f, c
    lines += [b"ET", b"Q"]
    patch_bytes(url["bt_s"], url["bt_e"], b"\n".join(lines))
    plan.append(f"    block {url['text']!r} -> {new_text!r} regenerated "
                f"(13 glyphs F9 + 't','y' from F8)  x={fmt(nx2[id(url)])}")

    regenerated = {id(title), id(multi), id(pg), id(url)}
    for it in seg2:
        if id(it) in regenerated:
            continue
        patch_x(it, nx2[id(it)])

    # ---- apply the edits ----------------------------------------------------------
    # page-space bounds of the new URL text (the link annotation rect must follow)
    lx0 = nx2[id(url)]
    lx1 = lx0 + width_mixed(url["font"], new_text, url["size"], "/F8")
    px0, _ = map_pt(url["ctm"], lx0, url["y"])
    px1, _ = map_pt(url["ctm"], lx1, url["y"])

    plan.append("4) hyperlink annotations")
    ann_uri = "https://pgpulse.va7.dev"
    plan.append(f"    {ann_uri} -> https://stayora.va7.dev")
    plan.append(f"    Rect x: {px0:.3f} .. {px1:.3f}  (y unchanged)")

    print("\n".join(plan))

    if not args.apply:
        print("\n(dry run — pass --apply to write)")
        return 0

    edits.sort(key=lambda t: t[0])
    for a, b in zip(edits, edits[1:]):
        if a[1] > b[0]:
            raise SystemExit(f"overlapping edits: {a} vs {b}")
    out = bytearray(raw)
    for s, e, new in reversed(edits):
        out[s:e] = new
    new_raw = bytes(out)

    if not BACKUP.exists():
        BACKUP.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PDF, BACKUP)
        print(f"\nbackup -> {BACKUP}")

    writer = PdfWriter()
    writer.clone_document_from_reader(reader)
    wpage = writer.pages[0]
    for a in wpage.get("/Annots", []):
        obj = a.get_object()
        act = obj.get("/A")
        if act and str(act.get("/URI", "")) == ann_uri:
            act[NameObject("/URI")] = TextStringObject("https://stayora.va7.dev")
            rect = obj.get("/Rect")
            if rect:
                obj[NameObject("/Rect")] = ArrayObject(
                    [FloatObject(px0), FloatObject(rect[1]),
                     FloatObject(px1), FloatObject(rect[3])]
                )
            print("annotation updated ->", act["/URI"], list(obj.get("/Rect", [])))

    from pypdf.generic import DecodedStreamObject

    stream = DecodedStreamObject()
    stream.set_data(new_raw)
    wpage[NameObject("/Contents")] = writer._add_object(stream)

    with open(PDF, "wb") as fh:
        writer.write(fh)
    print(f"wrote {PDF} ({PDF.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
