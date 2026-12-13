#!/usr/bin/env python3
"""intloc.py - TF:FoC PC .int localization toolkit.

Subcommands:
  scan      parse the 12 PC .int files into loc/units.jsonl
  glossary  extract proper-noun candidates, then build glossary.tsv from a seed table
  apply     write int_zhTW by replacing only translated text spans
  verify    structural / formatting / terminology checks (Error vs Warning)
  sync      copy verified int_zhTW into int
  reencode  convert copies to utf-16le (BOM) or big5
  testfile  build the single-string in-game encoding test (utf8 + utf16le)

Invariants: key, [section], ';' comment, '=' position, CRLF, and file-final
newline handling are never modified. Structural safety is proven by comparing a
"skeleton" (text spans replaced by markers) between source and target.
"""

import argparse
import collections
import datetime
import hashlib
import json
import os
import re
import shutil
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJ = os.path.dirname(ROOT)
SRC_DIR = os.path.join(PROJ, "01_英文原版_INT", "%ROOTDIR%TransGame", "Localization", "INT")
OUT_DIR = os.path.join(PROJ, "02_最終定稿文本_INT", "%ROOTDIR%TransGame", "Localization", "INT")
LOC_DIR = os.path.join(ROOT, "loc")
BATCH_DIR = os.path.join(LOC_DIR, "batches")

PC_FILES = [
    "UIText.int",
    "UIText_PC.int",
    "Launch.int",
    "TransGame.int",
    "TransGame_PC.int",
    "TransContent.int",
    "DLCMaps__TransGame.int",
    "Engine.int",
    "Subtitles.int",
    "Switchboard.int",
    "GFxUI.int",
    "OnlineSubsystemDemonware.int",
]
EXCLUDED = [
    "UIText_360.int",
    "UIText_PS3.int",
    "TransGame_360.int",
    "TransGame_PS3.int",
    "Engine_360.int",
    "Engine_PS3.int",
    "Descriptions.int",
]

KEY_FIELDS = {"Key", "KeyName", "Command", "Bind", "Binding"}

KEEP_EXACT = {
    "NULL",
    "Aux1",
    "Aux2",
    "Aux3",
    "Enable",
    "1",
    "0",
    "RegisterMedium",
    "RegisterLight",
    "RegisterDemiBold",
    "Energon Numbers",
    "Energon Numbers Wide",
    "Cybertron Glyphs Autobot",
    "Cybertron Glyphs Autobot Bold",
    "UI_GFxFonts_p.Fonts_EFIGS_GFX",
}

BRAND_ALLOWED = {
    "TRANSFORMERS",
    "TRANSFORMERS: Fall of Cybertron",
    "Xbox LIVE",
    "PlayStation Network",
    "PlayStation",
    "Xbox",
}

# ---------------------------------------------------------------- utilities


def disp_width(s):
    w = 0
    for ch in s:
        w += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return w


def has_cjk(s):
    return any("\u3400" <= ch <= "\u9fff" or "\uf900" <= ch <= "\ufaff" for ch in s)


def read_lines(path, encoding="utf-8"):
    raw = open(path, "rb").read()
    # 原始英文 .int 可能是 ANSI 位元組（如 PlayStation® 的 0xAE），用 surrogateescape 保留原樣
    text = raw.decode(encoding, "surrogateescape")
    trailing = text.endswith("\r\n") or text.endswith("\n")
    text = text.replace("\r\n", "\n")
    if text.endswith("\n"):
        text = text[:-1]
    return text.split("\n"), trailing


def write_lines(path, lines, trailing, encoding="utf-8"):
    text = "\r\n".join(lines) + ("\r\n" if trailing else "")
    data = text.encode(encoding, "surrogateescape")
    if encoding == "utf-16le":
        data = b"\xff\xfe" + data
    with open(path, "wb") as f:
        f.write(data)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ensure_dir(p):
    os.makedirs(p, exist_ok=True)


def jsonl_write(path, rows):
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8", newline="\n", errors="surrogatepass") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def jsonl_read(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path, "r", encoding="utf-8", errors="surrogatepass") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


# ---------------------------------------------------------------- parsing


def is_keep(source, fname):
    s = source.strip()
    if not s:
        return True, "empty"
    if fname == "GFxUI.int":
        return True, "config-only"
    if re.fullmatch(r"\$[\w.]+", s):
        return True, "localization-ref"
    if s in KEEP_EXACT:
        return True, "fixed-name"
    if re.fullmatch(r"[-+]?\d+(?:[.,]\d+)?\s*%?", s):
        return True, "numeric"
    return False, ""


def parse_line(line, fname, lineno, section):
    """Return text spans (units) of one line, with absolute offsets."""
    units = []
    if not line.strip():
        return units
    st = line.lstrip()
    if st.startswith("[") or st.startswith(";") or st.startswith("//"):
        return units
    if "=" not in line:
        return units
    eq = line.index("=")
    key = line[:eq].strip()
    rest = line[eq + 1:]
    lead = len(rest) - len(rest.lstrip(" "))
    body = rest[lead:]
    base = eq + 1 + lead
    core = body.rstrip(" ")
    if not core:
        return units

    def add(start, end, kind, field=None):
        src = line[start:end]
        keep, reason = is_keep(src, fname)
        units.append(
            {
                "file": fname,
                "line": lineno,
                "section": section,
                "key": key,
                "kind": kind,
                "field": field,
                "source": src,
                "start": start,
                "end": end,
                "keep": keep,
                "reason": reason,
            }
        )

    if core.startswith("(") and core.endswith(")") and len(core) > 1:
        for m in re.finditer(r'([A-Za-z_]\w*)\s*=\s*"([^"]*)"', core):
            field, content = m.group(1), m.group(2)
            if field in KEY_FIELDS:
                continue
            if not content.strip() or content.strip().startswith("$"):
                continue
            cs, ce = m.span(2)
            add(base + cs, base + ce, "struct", field)
    elif (
        core.startswith('"')
        and core.endswith('"')
        and len(core) >= 2
        and core.count('"') == 2
    ):
        add(base + 1, base + len(core) - 1, "wrapped")
    else:
        add(base, base + len(core), "plain")
    return units


def parse_file(fname, directory=SRC_DIR):
    path = os.path.join(directory, fname)
    lines, trailing = read_lines(path)
    per_line = []
    section = ""
    for i, line in enumerate(lines, 1):
        if line.startswith("["):
            section = line[1:-1]
        units = parse_line(line, fname, i, section)
        for n, u in enumerate(units):
            u["id"] = "%s:%d" % (fname, i) + ("" if n == 0 else "#%d" % n)
            u["index"] = n
        per_line.append(units)
    return lines, trailing, per_line


def skeleton_of(line, units):
    out = line
    for u in reversed(units):
        out = out[: u["start"]] + "\x01%d\x01" % u["index"] + out[u["end"]:]
    return out


# ---------------------------------------------------------------- patterns

PLACEHOLDER_PATTERNS = {
    "percent": re.compile(r"%[-0-9.#+ ]*[A-Za-z]"),
    "backtick": re.compile(r"`[A-Za-z]"),
    "brace": re.compile(r"\{[^}]{1,40}\}"),
    "button": re.compile(r"<<[^>]{1,40}>>"),
    "bslash_n": re.compile(r"\\n"),
    "ref": re.compile(r"\$[\w.]+"),
}
TAG_PATTERN = re.compile(r"</?[A-Za-z][^>]{0,80}>")


def signature(text):
    t = PLACEHOLDER_PATTERNS["button"].sub(" ", text)
    sig = {}
    for name, rx in PLACEHOLDER_PATTERNS.items():
        sig[name] = collections.Counter(rx.findall(text))
    sig["tags"] = collections.Counter(TAG_PATTERN.findall(t))
    return sig


def sig_equal(a, b):
    for k in a:
        if a[k] != b[k]:
            return False
    return True


def tag_sequence(text):
    t = PLACEHOLDER_PATTERNS["button"].sub(" ", text)
    return TAG_PATTERN.findall(t)


# ---------------------------------------------------------------- scan


def cmd_scan(args):
    ensure_dir(LOC_DIR)
    rows = []
    stats = {}
    total_units = total_keep = 0
    uniq = collections.Counter()
    for fname in PC_FILES:
        lines, trailing, per_line = parse_file(fname)
        n_u = n_k = 0
        for units in per_line:
            for u in units:
                if u["keep"]:
                    n_k += 1
                    continue
                n_u += 1
                uniq[u["source"]] += 1
                rows.append(u)
        total_units += n_u
        total_keep += n_k
        stats[fname] = {
            "lines": len(lines),
            "trailing_crlf": trailing,
            "translatable": n_u,
            "kept": n_k,
            "unique": len({u["source"] for p in per_line for u in p if not u["keep"]}),
            "sections": len({l[1:-1] for l in lines if l.startswith("[")}),
        }
        print(
            "%-32s lines=%-5d translatable=%-5d kept=%-3d unique=%-5d trailing_crlf=%s"
            % (fname, len(lines), n_u, n_k, stats[fname]["unique"], trailing)
        )
    jsonl_write(os.path.join(LOC_DIR, "units.jsonl"), rows)
    dup = sum(c for c in uniq.values() if c > 1)
    report = {
        "files": PC_FILES,
        "excluded": EXCLUDED,
        "translatable_units": total_units,
        "kept_spans": total_keep,
        "unique_sources": len(uniq),
        "duplicate_occurrences": dup,
        "per_file": stats,
        "generated": datetime.datetime.now().isoformat(timespec="seconds"),
    }
    with open(os.path.join(LOC_DIR, "scan_stats.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(
        "\nTOTAL translatable=%d kept=%d unique=%d dup_occurrences=%d"
        % (total_units, total_keep, len(uniq), dup)
    )
    return 0


# ---------------------------------------------------------------- glossary

CAP_SEQ = re.compile(
    r"\b[A-Z][A-Za-z0-9'\-]*(?:[ ]+[A-Z][A-Za-z0-9'\-]*){0,3}\b"
)

STOPWORDS = set(
    """A An The This That These Those You Your We Our I I'm I've I'll I'd It It's He She They Them
    Their His Her My Me Us What Who Where When Why How Which If But And Or Not No Yes So Then Now
    Just Like Get Go Set Use Press Hold Move Fire Jump New Old All Any Some More Most Other Into
    Out Up Down On In At To Of For With From By As Is Are Was Were Be Been Being Do Does Did Can
    Could Should Would Will May Might Must Have Has Had Please Try Keep Look Make Take Let Let's
    Don't Can't Won't Loading Stage Name Progress Description Complete Error Warning Cancel Back
    Next OK Continue Start Stop Play Level Mode Crew Squad Team Enemy Allies Damage Range Accuracy
    Rate Weapon Ammo Health Armor Shield Ability Boost Block Melee Reload Kill Kills Death Deaths
    Win Lose Won Lost Tie Game Match Round Score Stats Rank Leaderboard Player Players Online
    Offline Party Lobby Invite Friends Custom Character Characters Class Classes Unlock Unlocked
    Upgrade Upgrades Challenge Challenges Tutorial Option Options Setting Settings Save Load
    Delete Create Account Profile Sign Log In Out Menu Pause Resume Campaign Mission Chapter File
    Folder Map Maps Survival Escalation Domination Conquest Countdown After Before While Despite
    Because Something Nothing Everything Everyone Someone Nobody Always Never Maybe Perhaps
    Finally Suddenly Meanwhile However Therefore Instead Unless Until Since Though Although
    Welcome Good Bad Nice Great Yes No Way One Two Three Four Five Six Seven Eight Nine Ten
    Fires Fire Finds Find Fails Failed Increases Increase Speeds Speed Defense Attack Attacks
    Enemy Enemies Target Targets Player Players Nearby Range Damage Repair Support Explosion
    Weapons Ability Abilities Tool Tools Item Items Shield Shields Bomb Bombs Rocket Rockets
    Vehicle Form Robot Speed Health Ammo Cloak Recon Jam Gravity Beam Zone Turret Sentry
    Console Door Gate Lever Lift Lock Locks Node Nodes Wave Waves Level Levels Point Points""".split()
)


def cmd_glossary(args):
    ensure_dir(LOC_DIR)
    rows = jsonl_read(os.path.join(LOC_DIR, "units.jsonl"))
    counts = collections.Counter()
    files = collections.defaultdict(set)
    sample = {}
    for r in rows:
        text = r["source"]
        text = TAG_PATTERN.sub(" ", text)
        text = PLACEHOLDER_PATTERNS["button"].sub(" ", text)
        text = PLACEHOLDER_PATTERNS["brace"].sub(" ", text)
        text = text.replace("`", " ")
        for m in CAP_SEQ.finditer(text):
            phrase = m.group(0).strip()
            words = phrase.split()
            if not words or words[0] in STOPWORDS:
                continue
            counts[phrase] += 1
            files[phrase].add(r["file"])
            sample.setdefault(phrase, r["source"][:160])
    cands = [
        {
            "phrase": p,
            "count": c,
            "files": sorted(files[p]),
            "sample": sample[p],
        }
        for p, c in counts.items()
        if c >= 2
    ]
    cands.sort(key=lambda x: (-x["count"], x["phrase"]))
    with open(os.path.join(LOC_DIR, "candidates.json"), "w", encoding="utf-8") as f:
        json.dump(cands, f, ensure_ascii=False, indent=1)
    print("candidates (count>=2): %d -> loc/candidates.json" % len(cands))

    if not args.seed:
        return 0

    seed_rows = []
    with open(args.seed, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip() or line.startswith("#"):
                continue
            parts = line.split("\t")
            if parts[0] == "類別":
                continue
            while len(parts) < 4:
                parts.append("")
            seed_rows.append(
                {
                    "cat": parts[0].strip(),
                    "en": parts[1].strip(),
                    "zh": parts[2].strip(),
                    "origin": parts[3].strip(),
                }
            )

    missing = [r["en"] for r in seed_rows if r["en"] not in counts and r["en"] not in sample]
    out = []
    for r in seed_rows:
        c = counts.get(r["en"], 0)
        fl = sorted(files.get(r["en"], []))
        out.append(
            {
                "cat": r["cat"],
                "en": r["en"],
                "count": c,
                "files": "、".join(fl),
                "context": sample.get(r["en"], ""),
                "zh": r["zh"],
                "origin": r["origin"],
            }
        )
    out.sort(key=lambda x: (args.cat_order.index(x["cat"]) if x["cat"] in args.cat_order else 99, -x["count"], x["en"]))

    header = "類別\t原文\t出現次數\t出現檔案\t上下文範例\t參考譯名\t譯名來源\t定稿譯名\t備註"
    with open(os.path.join(LOC_DIR, "glossary.tsv"), "w", encoding="utf-8-sig", newline="\n") as f:
        f.write(header + "\n")
        for r in out:
            row = [
                r["cat"],
                r["en"],
                str(r["count"]),
                r["files"],
                r["context"].replace("\t", " "),
                r["zh"],
                r["origin"],
                "",
                "",
            ]
            f.write("\t".join(row) + "\n")

    groups = collections.OrderedDict()
    for r in out:
        groups.setdefault(r["cat"], []).append(r)
    with open(os.path.join(LOC_DIR, "glossary.md"), "w", encoding="utf-8") as f:
        f.write("# 專有名詞對照表（階段一產出）\n\n")
        f.write("> 「定稿譯名」欄位由你填寫；空白表示沿用參考譯名。標「待確認」者請優先確認。\n\n")
        for cat, items in groups.items():
            f.write("## %s（%d）\n\n" % (cat, len(items)))
            f.write("| 原文 | 參考譯名 | 次數 | 來源 |\n|---|---|---:|---|\n")
            for r in items:
                f.write(
                    "| %s | %s | %d | %s |\n"
                    % (r["en"], r["zh"] or "待確認", r["count"], r["origin"] or "-")
                )
            f.write("\n")
    print("glossary rows: %d -> loc/glossary.tsv, loc/glossary.md" % len(out))
    if missing:
        print("WARNING: seed entries not found in corpus: %s" % ", ".join(missing[:20]))
    unknown = [c for c in cands if c["phrase"] not in {r["en"] for r in out}]
    with open(os.path.join(LOC_DIR, "candidates_uncovered.json"), "w", encoding="utf-8") as f:
        json.dump(unknown[:400], f, ensure_ascii=False, indent=1)
    print("uncovered candidate phrases: %d -> loc/candidates_uncovered.json" % len(unknown))
    return 0


# ---------------------------------------------------------------- apply


def load_mapping(paths):
    mapping = {}
    dupes = []
    for p in paths:
        for r in jsonl_read(p):
            uid = r.get("id")
            zh = r.get("zh", r.get("target", ""))
            if not uid:
                continue
            if uid in mapping and mapping[uid] != zh:
                dupes.append(uid)
            mapping[uid] = zh
    return mapping, dupes


def cmd_apply(args):
    ensure_dir(OUT_DIR)
    for fname in os.listdir(SRC_DIR):
        shutil.copy2(os.path.join(SRC_DIR, fname), os.path.join(OUT_DIR, fname))
    paths = args.map or []
    if not paths and os.path.isdir(BATCH_DIR):
        paths = [
            os.path.join(BATCH_DIR, n)
            for n in sorted(os.listdir(BATCH_DIR))
            if n.endswith(".jsonl")
        ]
    mapping, dupes = load_mapping(paths)
    print("mapping entries: %d (conflicts: %d)" % (len(mapping), len(dupes)))
    unknown = set(mapping)
    applied = 0
    for fname in PC_FILES:
        lines, trailing, per_line = parse_file(fname)
        changed = 0
        for i, units in enumerate(per_line):
            line = lines[i]
            for u in reversed(units):
                if u["id"] in mapping:
                    zh = mapping[u["id"]]
                    line = line[: u["start"]] + zh + line[u["end"]:]
                    unknown.discard(u["id"])
                    changed += 1
            lines[i] = line
        write_lines(os.path.join(OUT_DIR, fname), lines, trailing, args.encoding)
        applied += changed
        print("%-32s applied=%-5d" % (fname, changed))
    if unknown:
        print("ERROR: %d unknown unit ids (first 10): %s" % (len(unknown), sorted(unknown)[:10]))
        return 2
    print("total applied: %d" % applied)
    return 0


# ---------------------------------------------------------------- verify


def load_keep_terms():
    keep = set(BRAND_ALLOWED)
    path = os.path.join(LOC_DIR, "glossary.tsv")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8-sig") as f:
            next(f, None)
            for line in f:
                parts = line.rstrip("\n").split("\t")
                if len(parts) >= 8 and parts[7].strip() in ("保留", "保留原文", "keep"):
                    keep.add(parts[1].strip())
    return keep


def cmd_verify(args):
    errors = []
    warnings = []
    keep_terms = load_keep_terms()
    forward = collections.defaultdict(set)
    total_units = translated = 0
    for fname in PC_FILES:
        spath = os.path.join(SRC_DIR, fname)
        tpath = os.path.join(OUT_DIR, fname)
        if not os.path.exists(tpath):
            errors.append("%s: missing in int_zhTW" % fname)
            continue
        s_lines, s_trail, s_per = parse_file(fname)
        t_lines, t_trail, t_per = read_lines(tpath, args.encoding)
        if s_trail != t_trail:
            errors.append("%s: final-newline changed" % fname)
        if len(s_lines) != len(t_lines):
            errors.append("%s: line count %d -> %d" % (fname, len(s_lines), len(t_lines)))
            continue
        for i, (units, tline) in enumerate(zip(s_per, t_lines)):
            if not units:
                if skeleton_of(s_lines[i], units) != tline:
                    errors.append("%s:%d non-unit line changed" % (fname, i + 1))
                continue
            if skeleton_of(s_lines[i], units) != skeleton_of(tline, units):
                errors.append("%s:%d skeleton mismatch" % (fname, i + 1))
                continue
            t_units = parse_line(tline, fname, i + 1, units[0]["section"] if units else "")
            by_index = {u["index"]: u for u in t_units}
            for u in units:
                if u["keep"]:
                    continue
                total_units += 1
                tu = by_index.get(u["index"])
                if tu is None:
                    errors.append("%s: missing target span" % u["id"])
                    continue
                src, zh = u["source"], tu["source"]
                translated += 1
                forward[src].add(zh)
                # placeholders / tags
                if not sig_equal(signature(src), signature(zh)):
                    errors.append("%s: placeholder/tag mismatch" % u["id"])
                if tag_sequence(src) != tag_sequence(zh):
                    errors.append("%s: tag order mismatch" % u["id"])
                if src.count("\\n") != zh.count("\\n"):
                    errors.append("%s: \\n count mismatch" % u["id"])
                # untranslated whole string
                if not has_cjk(zh) and not u["source"].strip() in keep_terms:
                    errors.append("%s: no Chinese in target (%r)" % (u["id"], zh[:40]))
                elif not has_cjk(zh) and zh.strip() == src.strip():
                    errors.append("%s: kept in English but not whitelisted" % u["id"])
                # mixed ascii -> warning
                if has_cjk(zh):
                    leftovers = [
                        w
                        for w in re.findall(r"[A-Za-z][A-Za-z0-9\-]{1,}", zh)
                        if w not in BRAND_ALLOWED
                    ]
                    if leftovers:
                        warnings.append("%s: ascii token(s) %s" % (u["id"], leftovers[:4]))
                # width
                if len(src.strip()) > 6:
                    w_src = disp_width(src.strip())
                    w_zh = disp_width(zh.strip())
                    if w_zh > 90 or (w_src and w_zh > w_src * 1.3):
                        warnings.append(
                            "%s: width %d -> %d (%s)" % (u["id"], w_src, w_zh, zh[:24])
                        )
                # punctuation
                if re.search(r"[\u4e00-\u9fff][,.;:!?][\u4e00-\u9fff]", zh):
                    warnings.append("%s: halfwidth punctuation inside Chinese" % u["id"])
    for src, targets in forward.items():
        if len(targets) > 1:
            errors.append("TM inconsistency for %r: %d variants" % (src[:40], len(targets)))
    # encoding & newline hygiene
    for fname in PC_FILES:
        tpath = os.path.join(OUT_DIR, fname)
        spath = os.path.join(SRC_DIR, fname)
        if not os.path.exists(tpath):
            continue
        sb, tb = open(spath, "rb").read(), open(tpath, "rb").read()
        if args.encoding == "utf-8":
            if tb.startswith(b"\xef\xbb\xbf"):
                errors.append("%s: unexpected UTF-8 BOM" % fname)
        else:
            if not tb.startswith(b"\xff\xfe"):
                errors.append("%s: missing UTF-16LE BOM" % fname)
        if sb.count(b"\r\n") != tb.count(b"\r\n") and args.encoding == "utf-8":
            errors.append("%s: CRLF count changed" % fname)
        if b"\r\r\n" in tb:
            errors.append("%s: CRCRLF appeared" % fname)
        if tb.decode(args.encoding).count("\ufffd") > sb.decode("utf-8").count("\ufffd"):
            errors.append("%s: new U+FFFD introduced" % fname)

    log_path = os.path.join(LOC_DIR, "verify.log")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write("encoding=%s\nunits=%d\n" % (args.encoding, total_units))
        f.write("ERRORS=%d WARNINGS=%d\n\n" % (len(errors), len(warnings)))
        for e in errors:
            f.write("ERROR   " + e + "\n")
        for w in warnings:
            f.write("WARN    " + w + "\n")
    print("units=%d errors=%d warnings=%d -> loc/verify.log" % (total_units, len(errors), len(warnings)))
    for e in errors[:20]:
        print("  ERROR  " + e)
    for w in warnings[:10]:
        print("  WARN   " + w)
    return 1 if errors else 0


# ---------------------------------------------------------------- sync / reencode


def cmd_sync(args):
    ok = 0
    for fname in PC_FILES:
        a = os.path.join(OUT_DIR, fname)
        b = os.path.join(SRC_DIR, fname)
        if not os.path.exists(a):
            print("missing %s" % fname)
            continue
        shutil.copy2(a, b)
        if sha256(a) == sha256(b):
            ok += 1
        else:
            print("HASH MISMATCH after copy: %s" % fname)
    print("synced %d/%d files" % (ok, len(PC_FILES)))
    return 0 if ok == len(PC_FILES) else 1


def cmd_reencode(args):
    src = args.source or OUT_DIR
    dst = args.dest or (OUT_DIR + "_" + args.to)
    ensure_dir(dst)
    bad = []
    for fname in PC_FILES:
        lines, trailing = read_lines(os.path.join(src, fname))
        if args.to == "utf16le":
            write_lines(os.path.join(dst, fname), lines, trailing, "utf-16le")
            continue
        out = []
        for i, line in enumerate(lines, 1):
            try:
                line.encode("big5")
                out.append(line)
            except UnicodeEncodeError as exc:
                bad.append((fname, i, line[max(0, exc.start - 10): exc.end + 10]))
                out.append(line.encode("big5", "replace").decode("big5"))
        write_lines(os.path.join(dst, fname), out, trailing, "big5")
    if bad:
        with open(os.path.join(LOC_DIR, "big5_unmappable.txt"), "w", encoding="utf-8") as f:
            for fname, i, frag in bad:
                f.write("%s:%d\t%s\n" % (fname, i, frag))
        print("big5 unmappable chars: %d -> loc/big5_unmappable.txt" % len(bad))
    print("reencoded -> %s (%s)" % (dst, args.to))
    return 0


def cmd_testfile(args):
    """One-string in-game test: MainMenu PressStart -> 按下{ButtonStart}開始."""
    base = os.path.join(ROOT, "int_test")
    for enc in ("utf8", "utf16le"):
        ensure_dir(os.path.join(base, enc))
    lines, trailing, per = parse_file("UIText.int")
    target_id = None
    for units in per:
        for u in units:
            if u["key"] == "PressStart" and u["section"] == "MainMenu":
                target_id = u["id"]
                break
    if not target_id:
        print("ERROR: PressStart not found")
        return 2
    zh = "按下{ButtonStart}開始"
    changed = 0
    for i, units in enumerate(per):
        line = lines[i]
        for u in reversed(units):
            if u["id"] == target_id:
                line = line[: u["start"]] + zh + line[u["end"]:]
                changed += 1
        lines[i] = line
    write_lines(os.path.join(base, "utf8", "UIText.int"), lines, trailing, "utf-8")
    write_lines(os.path.join(base, "utf16le", "UIText.int"), lines, trailing, "utf-16le")
    with open(os.path.join(base, "README.txt"), "w", encoding="utf-8") as f:
        f.write(
            "單條字串編碼／字型測試\n"
            "====================\n\n"
            "內容：只翻譯 UIText.int -> [MainMenu] PressStart（標題畫面「Press {ButtonStart}」）\n"
            "譯文：按下{ButtonStart}開始\n\n"
            "測試步驟：\n"
            "1. 先備份遊戲原檔 ...\\CookedPC\\...\\Localization\\INT\\UIText.int\n"
            "2. 複製 utf8\\UIText.int 覆蓋，啟動遊戲，看標題畫面的開始提示。\n"
            "   - 顯示「按下 (A) 開始」= UTF-8 可用\n"
            "   - 出現亂碼 / 空白 / 方框 = 換 utf16le\\UIText.int 再測\n"
            "3. 回報結果：utf8 正常 / 需 utf16le / 都亂碼（我再出 BOM 或 big5 變體）\n"
        )
    print("test files written: int_test/utf8/UIText.int, int_test/utf16le/UIText.int (%d change)" % changed)
    return 0


# ---------------------------------------------------------------- main


def main(argv=None):
    ap = argparse.ArgumentParser(description="TF:FoC .int localization toolkit")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("scan")
    p.set_defaults(func=cmd_scan)

    p = sub.add_parser("glossary")
    p.add_argument("--seed", help="TSV: 類別\\t原文\\t參考譯名\\t譯名來源")
    p.add_argument(
        "--cat-order",
        default="角色,陣營,武器,裝備,技能,地點,章節,模式,UI術語,品牌,其他",
    )
    p.set_defaults(func=cmd_glossary)

    p = sub.add_parser("apply")
    p.add_argument("--map", nargs="*", default=[])
    p.add_argument("--encoding", default="utf-8", choices=["utf-8", "utf-16le"])
    p.set_defaults(func=cmd_apply)

    p = sub.add_parser("verify")
    p.add_argument("--encoding", default="utf-8", choices=["utf-8", "utf-16le"])
    p.set_defaults(func=cmd_verify)

    p = sub.add_parser("sync")
    p.set_defaults(func=cmd_sync)

    p = sub.add_parser("reencode")
    p.add_argument("--to", required=True, choices=["utf16le", "big5"])
    p.add_argument("--source")
    p.add_argument("--dest")
    p.set_defaults(func=cmd_reencode)

    p = sub.add_parser("testfile")
    p.set_defaults(func=cmd_testfile)

    args = ap.parse_args(argv)
    if args.cmd == "glossary":
        args.cat_order = args.cat_order.split(",")
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
