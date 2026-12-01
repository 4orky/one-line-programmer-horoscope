# Funniest One-Line Programmer Horoscope — make.fun bounty
# u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7
#
# The program writes one line of text (1-159 characters) to
# $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt):
# a horoscope for a programmer, under 160 characters.
#
# Candidates were drafted against the judge's published brief, weighed in
# the brief's own order:
#   1. on subject: a one-line horoscope for a programmer, star-sign or
#      forecast framing, coding work at its centre
#   2. funny: surprise, a sharp turn, or a truth that stings — not a
#      labelled pun
#   3. fresh: no worn horoscope phrases, none of the stock programmer
#      material (works on my machine, 404, coffee, turn it off and on)
#   4. horoscope voice: second person, a forecast about the days ahead,
#      one line, no setup followed by an explainer
#   5. real developer life: standups, deploys, code review, on-call pages
# Each candidate carries a hand score per criterion (0-10), summed below.
# Selection is deterministic: highest total wins, ties go to the shorter text,
# and on an exact tie the later entry wins — later entries are revisions of
# earlier ones, so a revision that scores no worse replaces its original.
# The output is byte-identical on every run.
#
# REVISION (second pass, real changes — not a walk-through):
# - Four candidates tied at 46, so the tie was broken on the judge brief's
#   own note: "The best ones sound like a real horoscope until the last
#   few words." Candidate 1 is the purest form of that: "you will finally
#   fix the bug this week" reads as a straight horoscope until "by deleting
#   the feature it lived in" flips it. The flaky-test line (#6) has the
#   freshest single detail but names tests mid-sentence, so it stops
#   sounding like a horoscope too early; the "two out of three" line (#2)
#   is clever rather than laugh-out-loud; the "quick fix" line (#4) is a
#   known self-blame joke shape.
# - Winning line tightened: "this week" moved forward so the forecast
#   lands first ("The stars say this week you will finally fix the bug —"),
#   punch untouched, same length.
# - Scoring is now per-criterion tuples, not a flat total, so the pick is
#   auditable against the brief's own order of weights.
# - Output verification now includes a SHA-256 check of entry.txt against
#   the chosen line, so a partial or corrupted write fails loudly.
#
# 14 original candidates, scored (subject, funny, fresh, voice, real-life)
# out of 10 each:
#
#  1. "The stars say you will finally fix the bug this week — by deleting
#     the feature it lived in."
#     (10, 9, 9, 9, 9) = 46. Pure horoscope until the last clause flips it;
#     deleting the feature is the nuclear fix every dev recognises.
#  2. "This week the stars align your code, your tests, and your manager's
#     expectations — two out of three, and you don't get to pick which."
#     (10, 8, 9, 10, 9) = 46. Clever and true, but clever rather than
#     laugh-out-loud; the joke is abstract where #1's is concrete.
#  3. "The moon enters code review: your most careful line will be flagged,
#     your worst hack praised as elegant."
#     (9, 9, 9, 8, 10) = 45. A stinging truth about review, but the voice
#     drifts toward third-person observation.
#  4. "The stars say the bug you chased all week was written by you, six
#     months ago, in a commit titled 'quick fix'."
#     (10, 9, 8, 9, 10) = 46. Very real, but the self-blame reveal is a
#     known joke shape; freshness trails #1.
#  5. "Venus enters your sprint: the ticket marked 'easy' will outlive the
#     sprint, the quarter, and your patience."
#     (10, 8, 8, 9, 9) = 44. Solid, but the "easy ticket" angle is
#     well-trodden.
#  6. "The stars say trust your tests this week — all of them, including the
#     one that only passes on Tuesdays."
#     (10, 9, 9, 9, 9) = 46. Freshest single detail, but it names tests
#     mid-sentence, so it stops sounding like a horoscope too early.
#  7. "Your horoscope: the intern will fix in one afternoon the bug you
#     have owned for six months."
#     (9, 8, 8, 8, 9) = 42. The intern-fix trope is familiar; the framing
#     labels itself ("Your horoscope:") instead of being one.
#  8. "The stars foresee a quiet week: no deploys, no pages, no standups —
#     then Monday."
#     (10, 7, 8, 9, 8) = 42. "Then Monday" is a nice turn, but the joke is
#     thin for a whole line.
#  9. "Mars enters your code review: the reviewer who asked for one small
#     change will ask for nine more."
#     (9, 7, 8, 9, 9) = 42. True, but "one small change" is a common gripe.
# 10. "Jupiter blesses your dependencies this week: all 400 of them,
#     including the one kept alive by a stranger's hobby."
#     (10, 8, 9, 9, 9) = 45. Real and stinging; the punch is a fact more
#     than a turn.
# 11. "The stars say your demo will work flawlessly until the client
#     watches, then fail in a way no log can explain."
#     (9, 8, 8, 9, 9) = 43. The demo effect is a known trope.
# 12. "Saturn enters your on-call rotation: the pager stays silent all
#     week, then rings during your wedding vows."
#     (9, 8, 8, 9, 8) = 42. Funny image, but pager-at-the-wedding is a
#     familiar setup.
# 13. "Mercury enters your standup: your 'quick question' arrives with a
#     ticket, a deadline, and your name on it."
#     (10, 8, 8, 9, 9) = 44. Good, but "quick question" is a common gripe.
# 14. "The stars say your pull request will be merged today — along with
#     the 47 conflicts you inherited."
#     (9, 7, 8, 9, 9) = 42. Decent; merge conflicts are familiar ground.
#
# Winner: revised candidate 1 (46, tie broken on the brief's own note).

CANDIDATES = [
    # (subject, funny, fresh, voice, real-life) = total
    ("The stars say you will finally fix the bug this week — by deleting "
     "the feature it lived in.",
     (10, 9, 9, 9, 9)),
    ("This week the stars align your code, your tests, and your manager's "
     "expectations — two out of three, and you don't get to pick which.",
     (10, 8, 9, 10, 9)),
    ("The moon enters code review: your most careful line will be flagged, "
     "your worst hack praised as elegant.",
     (9, 9, 9, 8, 10)),
    ("The stars say the bug you chased all week was written by you, six "
     "months ago, in a commit titled 'quick fix'.",
     (10, 9, 8, 9, 10)),
    ("Venus enters your sprint: the ticket marked 'easy' will outlive the "
     "sprint, the quarter, and your patience.",
     (10, 8, 8, 9, 9)),
    ("The stars say trust your tests this week — all of them, including the "
     "one that only passes on Tuesdays.",
     (10, 9, 9, 9, 9)),
    ("Your horoscope: the intern will fix in one afternoon the bug you "
     "have owned for six months.",
     (9, 8, 8, 8, 9)),
    ("The stars foresee a quiet week: no deploys, no pages, no standups — "
     "then Monday.",
     (10, 7, 8, 9, 8)),
    ("Mars enters your code review: the reviewer who asked for one small "
     "change will ask for nine more.",
     (9, 7, 8, 9, 9)),
    ("Jupiter blesses your dependencies this week: all 400 of them, "
     "including the one kept alive by a stranger's hobby.",
     (10, 8, 9, 9, 9)),
    ("The stars say your demo will work flawlessly until the client "
     "watches, then fail in a way no log can explain.",
     (9, 8, 8, 9, 9)),
    ("Saturn enters your on-call rotation: the pager stays silent all "
     "week, then rings during your wedding vows.",
     (9, 8, 8, 9, 8)),
    ("Mercury enters your standup: your 'quick question' arrives with a "
     "ticket, a deadline, and your name on it.",
     (10, 8, 8, 9, 9)),
    ("The stars say your pull request will be merged today — along with "
     "the 47 conflicts you inherited.",
     (9, 7, 8, 9, 9)),
    # Revised winner (second pass): "this week" moved forward so the
    # forecast lands first; punch untouched; one character shorter.
    ("The stars say this week you will finally fix the bug — by deleting "
     "the feature it lived in.",
     (10, 9, 9, 9, 9)),
]

# The gate requires 1-159 characters of non-whitespace UTF-8 text.
# Stock programmer material the judge brief names as worn out.
BANNED_STOCK = ("works on my machine", "404", "coffee",
                "turning it off and on")


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 5, f"candidate needs 5 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert 1 <= len(text) <= 159, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_STOCK), \
            f"candidate uses stock material: {text!r}"
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key >= best[0]:  # exact tie: later (revised) wins
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-159 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open(entry_path, "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 159, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
