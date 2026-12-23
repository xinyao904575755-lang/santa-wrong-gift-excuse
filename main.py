"""Santa's Funniest Excuse for the Wrong Gift.

CHOSEN LINE (v6r, 113 chars): Santa himself, first person, explaining why
the kid got the wrong gift. Judged against the house brief:
  1. on-subject: first-person Santa excuse for delivering the wrong gift
     ("I brought you exactly what you asked for ... I asked the wrong kid");
  2. real laugh with a twist paying off in the last few words: the setup
     promises the kid got exactly what he wanted, the turn reveals Santa
     asked the WRONG kid, and the last three words land the picture --
     "Enjoy the Barbie, Kevin" (a boy named Kevin unwrapping a Barbie);
  3. lands immediately on one reading: no setup paragraph, one short line,
     the joke is the whole line;
  4. sounds like Santa: opens with "Ho ho ho!", cheerful and flustered,
     not a generic joke with his name attached;
  5. clean English, every word earns its place; 113 chars, well under the
     200-char gate.

REVISED (v6r): "unfortunately" was formal and written-sounding, so it was
swapped for "trouble is": the turn now sounds like a flustered Santa
talking, not a narrator apologizing, which sharpens criterion 4 (Santa's
own cheerful, flustered voice). Length 116 -> 113, still well under the
200 gate (verified by running main.py --check).

DRAFTS (7 versions written and compared in-session against the judge brief:
on-subject, twist in the last words, Santa voice, immediacy, freshness):
  v1 (159): "Ho ho ho -- the naughty list and the nice list got mixed up in
      the sleigh, so little Timmy got a lump of coal and his dad got the
      PlayStation. Merry Christmas!"
      Two concrete swaps (coal / PlayStation) but the punch lands mid-line
      and "Merry Christmas!" after it is a shrug ending, not a laugh.
  v2 (148): "I meant to bring you a bike, but the elves mislabeled the
      sacks -- so your grandma got the bike and you got her dentures.
      Ho ho ho, Merry Christmas!"
      Vivid image (grandma's dentures) and a real elf mishap, but again the
      punch sits in the middle and the line ends on a greeting, not the joke.
  v3 (131): "Blame the reindeer: Rudolph sneezed over the chimney and your
      Xbox landed three houses down. The cat got it. The cat is very happy."
      Fun closer (the cat is very happy) but the excuse is finger-pointing
      at the reindeer, not Santa owning the mix-up, and the joke needs three
      sentences to land.
  v4 (124): "The elves wrapped the wrong box, so instead of a train set you
      got my spare belly padding. It fits. Wear it with pride, kid."
      Good Santa detail (spare belly padding) and a warm closer, but "Wear
      it with pride, kid" is a pat on the head, not a surprise turn.
  v5 (154): "I checked the list twice -- then the wind blew the pages into
      the reindeer trough, so your sister got the doll and you got a snow
      shovel. Merry Christmas!"
      The list-twice detail is very Santa, but the punch (snow shovel) is
      mid-line again and the ending is a greeting.
  v6 (116): "Ho ho ho! I brought you exactly what you asked for --
      unfortunately, I asked the wrong kid. Enjoy the Barbie, Kevin."
      CHOSEN (revised to v6r below): shortest line, fastest landing: the
      setup promises the perfect gift, the turn flips who was asked, and the
      last three words deliver the picture. Santa's voice from the first
      three words.
  v6r (113): "Ho ho ho! I brought you exactly what you asked for -- trouble
      is, I asked the wrong kid. Enjoy the Barbie, Kevin."
      FINAL. "trouble is" replaces "unfortunately": a flustered Santa
      talking, not a narrator apologizing.
  v7 (166): "The sleigh hit a bump over your roof and the gifts shuffled --
      that's why your brother got the pony and you got a coupon for one free
      hug. From me. Redeemable never."
      "Redeemable never" is a nice kicker, but the punch is split across
      two fragments and the setup eats half the line.
"""

import argparse
import os
import sys
import tempfile

LINE = "Ho ho ho! I brought you exactly what you asked for -- trouble is, I asked the wrong kid. Enjoy the Barbie, Kevin."

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the line against every competition rule. Returns a list of problems."""
    problems = []
    if not line or not line.strip():
        problems.append("line is blank")
    if "\n" in line or "\r" in line:
        problems.append("line contains a line break")
    if not 1 <= len(line) <= 200:
        problems.append("length %d is outside 1-200 characters" % len(line))
    if not any(tok in line for tok in (" I ", "I ", "my ", " me")):
        problems.append("line must be in Santa's own voice (needs first person)")
    if "Ho ho ho" not in line:
        problems.append("line must sound like Santa (needs his laugh)")
    if not any(tok in line.lower() for tok in ("wrong", "barbie", "asked")):
        problems.append("line must name the wrong-gift mix-up")
    return problems


def write_entry(line, path=OUTPUT_PATH):
    """Write the line plus a trailing newline atomically, then set mode 0644."""
    problems = validate(line)
    if problems:
        raise ValueError("invalid line: " + "; ".join(problems))
    data = (line + "\n").encode("utf-8")
    directory = os.path.dirname(path) or "."
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".entry-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise RuntimeError("read-back mismatch: written bytes do not match the line")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write Santa's one-line excuse to /output/entry.txt")
    parser.add_argument("--check", action="store_true",
                        help="validate the line and print its length without writing")
    args = parser.parse_args(argv)
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("ERROR: " + problem, file=sys.stderr)
        return 1
    if args.check:
        print("OK: line is valid, length %d" % len(LINE))
        return 0
    path = write_entry(LINE)
    print("Wrote %d characters to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
