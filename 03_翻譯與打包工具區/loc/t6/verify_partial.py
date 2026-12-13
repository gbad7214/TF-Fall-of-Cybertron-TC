#!/usr/bin/env python3
"""Partial verify for a subset of Switchboard.int units (T6 staged rollout).

Usage: python loc/t6/verify_partial.py b026 b027 ...
Only units present in the given batches are validated; the not-yet-translated
remainder is expected to still be English and is ignored by the text checks
(but file hygiene is still checked).

Mirrors tools/intloc.py cmd_verify checks for the subset.
"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import intloc  # noqa: E402

SRC_DIR = os.path.join(ROOT, "INT")
OUT_DIR = os.path.join(ROOT, "int_zhTW")
LOC_DIR = os.path.join(ROOT, "loc")
FNAME = "Switchboard.int"
GENERIC_CATS = {"UI術語", "零件"}
NOTE_MARKERS = ("語境", "複數", "單數", "譯為", "括號")


def main():
    batches = sys.argv[1:]
    if not batches:
        print("usage: verify_partial.py b026 ...")
        return 2
    ids = set()
    for b in batches:
        p = os.path.join(HERE, "%s_input.jsonl" % b)
        for line in open(p, encoding="utf-8"):
            if line.strip():
                ids.add(json.loads(line)["id"])

    terms = intloc.load_glossary()
    keep_terms = intloc.load_keep_terms(terms)
    notes = intloc.glossary_notes(terms)

    s_lines, s_trail, s_per = intloc.parse_file(FNAME, SRC_DIR)
    t_lines, t_trail = intloc.read_lines(os.path.join(OUT_DIR, FNAME))
    errors, warnings = [], []
    if s_trail != t_trail:
        errors.append("%s: final-newline changed" % FNAME)
    if len(s_lines) != len(t_lines):
        errors.append("%s: line count %d -> %d" % (FNAME, len(s_lines), len(t_lines)))
        print("\n".join(errors))
        return 1

    forward = collections.defaultdict(set)
    covered = 0
    for i, (units, tline) in enumerate(zip(s_per, t_lines), 1):
        if not units:
            if intloc.skeleton_of(s_lines[i - 1], units) != tline:
                errors.append("%s:%d non-unit line changed" % (FNAME, i))
            continue
        t_units = intloc.parse_line(tline, FNAME, i, "")
        if len(t_units) != len(units):
            errors.append("%s:%d unit count %d -> %d" % (FNAME, i, len(units), len(t_units)))
            continue
        if intloc.skeleton_of(s_lines[i - 1], units) != intloc.skeleton_of(tline, t_units):
            errors.append("%s:%d skeleton mismatch" % (FNAME, i))
            continue
        by_index = {u["index"]: u for u in t_units}
        for u in units:
            if u["keep"] or u["id"] not in ids:
                continue
            covered += 1
            tu = by_index.get(u["index"])
            if tu is None:
                errors.append("%s: missing target span" % u["id"])
                continue
            src, zh = u["source"], tu["source"]
            if not intloc.sig_equal(intloc.signature(src), intloc.signature(zh)):
                errors.append("%s: placeholder/tag mismatch" % u["id"])
            if intloc.tag_sequence(src) != intloc.tag_sequence(zh):
                errors.append("%s: tag order mismatch" % u["id"])
            if src.count("\\n") != zh.count("\\n"):
                errors.append("%s: \\n count mismatch" % u["id"])
            ascii_key = re.fullmatch(r"(?:[A-Z]|;|/|Shift|Control|Tab|Escape)", src.strip())
            if (
                not intloc.has_cjk(zh)
                and not intloc.is_keep_source(src, keep_terms)
                and not ascii_key
                and not intloc.is_template_only(src)
                and not intloc.is_key_name(src)
            ):
                errors.append("%s: no Chinese in target (%r)" % (u["id"], zh[:40]))
            if not intloc.has_cjk(zh):
                continue
            forward[src].add(zh)
            leftovers = [
                w
                for w in re.findall(
                    r"[A-Za-z][A-Za-z0-9\-]{1,}",
                    intloc.PLACEHOLDER_PATTERNS["button"].sub(
                        " ",
                        intloc.TAG_PATTERN.sub(
                            " ",
                            intloc.PLACEHOLDER_PATTERNS["brtag"].sub(
                                " ",
                                intloc.PLACEHOLDER_PATTERNS["brace"].sub(" ", zh),
                            ),
                        ),
                    ),
                )
                if w not in intloc.BRAND_ALLOWED and w not in keep_terms
            ]
            if leftovers:
                warnings.append("%s: ascii token(s) %s" % (u["id"], leftovers[:4]))
            if len(src.strip()) > 6:
                w_src = intloc.disp_width(src.strip())
                w_zh = intloc.disp_width(zh.strip())
                if w_zh > 90 or (w_src and w_zh > w_src * 1.3):
                    warnings.append("%s: width %d -> %d (%s)" % (u["id"], w_src, w_zh, zh[:24]))
            if re.search(r"[\u4e00-\u9fff][,.;:!?][\u4e00-\u9fff]", zh):
                warnings.append("%s: halfwidth punctuation inside Chinese" % u["id"])
            src_low = src.strip().lower()
            ability_ctx = (
                u["section"].endswith("TnDataProvider_Ability")
                or u["section"] == "ChapterAbilities"
                or "shockwave attack" in src_low
                or "shockwave ability" in src_low
                or "shockwave" in u["section"].lower()
            )
            for t in terms:
                if len(t["en"]) < 2 or t["low"] not in src_low:
                    continue
                if not t["pattern"].search(src):
                    continue
                if t["cat"] in GENERIC_CATS and src_low != t["low"]:
                    continue
                if t["en"] == "Shockwave" and ability_ctx:
                    continue
                if t["en"] == "Domination" and u["section"].startswith("TnXpEventTypeKillDomination"):
                    continue
                if t["keep"] or not t["core"]:
                    continue
                if t["core"] not in zh:
                    warnings.append("%s: term %r expected %r" % (u["id"], t["en"], t["core"]))
            for frag in notes:
                if frag in zh:
                    errors.append("%s: glossary note leaked: %s" % (u["id"], frag[:24]))
            if re.search(r"\bShockwave\b", src) and not ability_ctx:
                if "震波" in zh.replace("震盪波", ""):
                    errors.append("%s: 震波 used for character Shockwave" % u["id"])

    for src, targets in forward.items():
        if len(targets) > 1:
            msg = "TM inconsistency for %r: %d variants" % (src[:40], len(targets))
            if len(src.strip()) >= 20:
                errors.append(msg)
            else:
                warnings.append(msg)

    spath = os.path.join(SRC_DIR, FNAME)
    tpath = os.path.join(OUT_DIR, FNAME)
    sb, tb = open(spath, "rb").read(), open(tpath, "rb").read()
    if tb.startswith(b"\xef\xbb\xbf"):
        errors.append("%s: unexpected UTF-8 BOM" % FNAME)
    if sb.count(b"\r\n") != tb.count(b"\r\n"):
        errors.append("%s: CRLF count changed" % FNAME)
    if b"\r\r\n" in tb:
        errors.append("%s: CRCRLF appeared" % FNAME)
    if tb.decode("utf-8").count("\ufffd") > sb.decode("utf-8").count("\ufffd"):
        errors.append("%s: new U+FFFD introduced" % FNAME)

    print("checked units=%d (batches %s)" % (covered, ",".join(batches)))
    print("errors=%d warnings=%d" % (len(errors), len(warnings)))
    for e in errors[:40]:
        print("  ERROR  " + e)
    for w in warnings[:30]:
        print("  WARN   " + w)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
