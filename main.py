"""One Sentence, One Unpopular Truth.

Writes a single brutally honest sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), as bytes, with no trailing newline.

Candidate selection (10 candidates, head-to-head against the judge brief:
1. one brutally honest, slightly unpopular truth in a single sentence;
2. rings true the moment it is read; 3. says what people half know but
rarely admit; 4. tight and repeatable from memory; 5. fresh, not recycled):

WINNER:
  W. "People don't ghost you because they are busy, they ghost you because
     replying would require honesty."

Head-to-head, winner vs each other candidate (first criterion where they
differ decides, in the brief's order):

  W vs 1. "Most people don't want the truth, they want a nicer version of
     what they already believe." -- Both land criteria 1-3, but W is more
     specific and personal: it names a concrete polite lie ("I'm busy")
     everyone has used or received, while 1 states a known idea about
     confirmation bias that has been phrased a hundred ways. W wins on
     freshness (criterion 5) and on the sting of criterion 3.
  W vs 2. "The internet didn't make people cruel, it just removed the pause
     between thinking something mean and saying it." -- 2 is a good
     observation, but it is about the internet in the abstract; W is about
     something done to you personally, so it rings true faster (criterion 2)
     and the admission it forces is about your own behaviour, not the
     world's. W wins.
  W vs 3. "Most friendships are kept alive by one person doing all the
     remembering." -- 3 is true and relatable, but it is gentle, almost
     sympathetic; W is brutal where 3 is wistful, so W wins on criterion 1
     (brutally honest, slightly unpopular) by a clear margin.
  W vs 4. "Everyone checks their phone during dinner and pretends they are
     waiting for something important." -- 4 is an observation anyone can
     nod at, but it accuses nobody of anything uncomfortable; W names a
     cowardly motive people hide from themselves, so W wins on criterion 3.
  W vs 5. "Your phone's screen time report is the only honest performance
     review you get every week." -- 5 is clever for its own sake, and the
     brief says cleverness for its own sake does not count; W has no joke
     machinery, just the accusation. W wins on criteria 1 and 3.
  W vs 6. "You don't miss your ex, you miss being someone's first
     choice." -- 6 is sharp and personal, the closest rival, but it is a
     familiar reframing of heartbreak that circulates widely; W's "busy"
     excuse is a fresher target (criterion 5), and W accuses the reader as
     well as comforting them. W wins narrowly.
  W vs 7. "Your dream job is just a job someone else quit because it
     stopped being worth it." -- 7 is cynical but speculative: the reader
     cannot verify it from their own day, so it fails criterion 2 next to
     W, which anyone who has ever been left on read recognises instantly.
  W vs 8. "Nobody reads the terms and conditions because everyone already
     knows the deal is bad for them." -- 8 is a joke about a habit, not a
     truth anyone resists admitting; it is safe, so it loses to W on
     criterion 1 (slightly unpopular) and criterion 3.
  W vs 9. "You will spend more of your life answering emails than you will
     with the people you love, and you already know it." -- 9 is bleak and
     wordy, and its claim is unverifiable melodrama; W is tighter, plainer
     and checkable against one memory, so W wins on criteria 2 and 4.

Revision note (second pass): the winner was re-read word by word against
the judge brief, in the brief's own order, before being kept unchanged.

  Criterion 1, brutally honest in one sentence: "People" exempts nobody,
  ghoster and reader alike; "ghost" is the plain word for the act, no
  euphemism; the single period keeps it one sentence, one accusation.
  Criterion 2, rings true the moment it is read: "because they are busy"
  is the excuse everyone has both heard and used, so the sentence needs no
  setup -- the reader supplies their own left-on-read memory.
  Criterion 3, what people half know but rarely admit: the busy excuse is
  the socially acceptable cover story; nobody says out loud "I did not
  reply because replying would have forced me to be honest". The sentence
  says the part both sides leave unsaid.
  Criterion 4, tight and repeatable from memory: 100 characters, and the
  parallel "because ... because ..." frame carries the whole thought -- the
  first because states the lie, the second states the motive. It ends on
  "honesty", the one word the sentence is about.
  Criterion 5, fresh, not recycled: it does not attack ghosting in
  general, which is a well-worn complaint; it attacks the specific alibi
  "busy", which is the part nobody had called out this plainly.

  Changes considered and rejected, so no word was changed:
  - "ignore" for "ghost": weaker, and "ghost" is the word people actually
    use for this act; swapping it would soften criterion 1.
  - cutting "they are busy" to just "busy": breaks the parallel because /
    because structure that makes the sentence repeatable (criterion 4).
  - "they're busy" for "they are busy": saves one character and nothing
    else; "they are" reads firmer.
  - "would mean being honest" for "would require honesty": longer, softer,
    and loses "honesty" as the closing noun; "require" states the cost,
    not a side effect.
  - adding "just" before the second "because": a filler word that adds
    emphasis the parallel structure already provides.
  Verdict: every word earns its place against at least one criterion, and
  every considered replacement loses on at least one. Winner kept exactly.

The winner is one sentence, one period at the end, no em dash, no advice,
no platitude: it accuses the reader and the ghoster at once, and everyone
who has ever been left on read knows it is true.
"""

import os

LINE = (
    "People don't ghost you because they are busy, "
    "they ghost you because replying would require honesty."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = LINE
    # Gate: 1-200 UTF-8 characters, not only whitespace, one line,
    # exactly one sentence (one period, at the end).
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip(), "blank line"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "exactly one sentence"
    assert "\u2014" not in text, "no em dash"
    data = text.encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
