#!/usr/bin/env python3
# Draft notes (houseplant-excuse-dec27):
# 1. Brief: one sentence, the excuse a houseplant gives for dying
#    while its owner was away on holiday; funniest wins.
# 2. Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
# 3. Voice first: the plant itself pleads, petty and wounded,
#    never a narrator describing a dead plant from outside.
# 4. Rejected stock puns on leaves, roots and dying; the brief
#    explicitly rewards fresh, specific wording over puns.
# 5. Rejected a generic "you forgot to water me" complaint:
#    true, but every entrant can write it, so it cannot win.
# 6. The specific detail that carries this draft is the neighbour
#    faithfully watering the fake plant while the real one thirsts.
# 7. That image does three jobs at once: neglect, absurdity, and
#    proof the plant watched it happen and kept score.
# 8. "Thimble of water" and "drawn curtain" compress the two
#    classic causes, thirst and darkness, into four words each.
# 9. Structure is apology, evidence, verdict: sorry, but, so.
# 10. "Took the hint" makes dying a decision, not an accident,
#     which is where the petty comedy lives.
# 11. "Checked out" echoes the owner's holiday hotel without
#     naming it, and lands as the final two words.
# 12. One sentence only, one joke only; nothing after the laugh.
# 13. No links, no account names, no personal details.
# 14. Length is checked in code below against the 200 cap.
import os

ENTRY = (
    "Sorry I died while you were on holiday, but you left me one thimble "
    "of water, a drawn curtain, and a neighbour who faithfully watered "
    "the fake plant, so I took the hint and checked out."
)


def main() -> None:
    # Gate self-check: 1..200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"length {len(ENTRY)} outside 1..200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
