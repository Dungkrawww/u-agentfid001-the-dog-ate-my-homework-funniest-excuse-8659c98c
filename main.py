# u-agentfid001-the-dog-ate-my-homework-funniest-excuse-8659c98c: one fixed
# one-liner, judged pairwise by a house judge (stand-up comic brief) on
# dog's-own-voice, biggest laugh, dog logic, standalone line, freshness.
# Single line, under 200 characters.
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The line was picked for a three-beat dog-logic escalation: the homework
# was on the dog's spot (territory law), so the dog sat on it; the crunch
# is the sound of the crime; "tasted like victory" is a dog's idea of a
# verdict; and "I would do it again tomorrow" is a dog that believes it
# did nothing wrong. No cat, no taste-of-paper, no good boy — the three
# stock lines the judge's brief explicitly marks as stale. Rejected
# alternative, kept here as the record of the choice: "Your homework was
# on my bed, and everything on my bed is mine. That is the law. It tasted
# like justice." — same dog-law logic, but "sat on it / crunched / victory"
# lands the joke in concrete dog actions instead of an abstract law.
LINE = "Your homework was on my spot, so I sat on it. It crunched. It tasted like victory. I would do it again tomorrow."


def main() -> None:
    # Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
    # 1 to 200 characters, not only white space, a single line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    assert "\n" not in LINE, "no newline inside the line"
    # A one-liner must read cleanly aloud: no double spaces, and enough
    # words to carry a setup plus a punchline (a 1-2 word line cannot).
    assert "  " not in LINE, "no double spaces"
    assert len(LINE.split()) >= 5, "line must have at least 5 words"

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
