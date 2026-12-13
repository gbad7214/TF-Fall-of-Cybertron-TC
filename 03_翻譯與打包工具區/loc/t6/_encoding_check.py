# -*- coding: utf-8 -*-
import os
files = ["UIText.int","UIText_PC.int","Launch.int","TransGame.int","TransGame_PC.int",
         "TransContent.int","DLCMaps__TransGame.int","Engine.int","Subtitles.int",
         "Switchboard.int","GFxUI.int","OnlineSubsystemDemonware.int"]
print("%-32s %6s %6s %6s %6s %5s %5s %s" % ("file","src_ln","zh_ln","src_crlf","zh_crlf","bomE","bomZ","trail"))
ok = True
for f in files:
    sb = open(os.path.join("INT", f), "rb").read()
    tb = open(os.path.join("int_zhTW", f), "rb").read()
    sl = sb.count(b"\r\n") if b"\r\n" in sb else sb.count(b"\n")
    tl = tb.count(b"\r\n") if b"\r\n" in tb else tb.count(b"\n")
    se = b"\xef\xbb\xbf" in sb[:3]
    te = b"\xef\xbb\xbf" in tb[:3]
    st = sb.endswith(b"\r\n") or sb.endswith(b"\n")
    tt = tb.endswith(b"\r\n") or tb.endswith(b"\n")
    good = sl == tl and (b"\r\n" in sb) == (b"\r\n" in tb) and se == te and st == tt
    ok = ok and good
    print("%-32s %6d %6d %6d %6d %5s %5s %s%s" % (f, sl, tl, sb.count(b"\r\n"), tb.count(b"\r\n"),
          se, te, tt, "" if good else "  <-- MISMATCH"))
print("ALL OK" if ok else "MISMATCH FOUND")

# no new U+FFFD
for f in files:
    s = open(os.path.join("INT", f), "rb").read().decode("utf-8", "replace")
    t = open(os.path.join("int_zhTW", f), "rb").read().decode("utf-8", "replace")
    if t.count("\ufffd") > s.count("\ufffd"):
        print("FFFD increased:", f)
