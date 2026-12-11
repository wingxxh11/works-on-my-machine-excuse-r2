#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — R1 revision entry.

Writes one excuse line (<=200 chars, one line) to /output/entry.txt.

R1 EVIDENCE (live board, round 1 judged 2026-12-11T17:31:52Z):
the counted double-click entry ranked 1924/2848 (score 454985),
bottom third, paid places 3. The double-click family is the
brief's canonical example and the field crowded it out. This
revision changes mechanism family (Exp-053 decisive clause (a)).

GATE (tools/micro_preference_gate.md, CAP-23 recalibrated;
0-3 per brief criterion, lexicographic C1->C5, much-more clause:
a later diff >=2 overrides a 1-point earlier win). Criteria:
C1 is a one-line excuse after "it works on my machine" for a thing
   that fails everywhere else (a non-excuse loses to any excuse)
C2 humour lands in one read, no second pass needed
C3 names the exact thing that differed (cache, timezone, undocumented
   env var, double click) -- specific, not a generic bug joke
C4 names the exact hour it broke or the exact person watching
C5 sounds like the sentence every reader has said after a green
   local test (relatable)
Sealed scorer gate: /output/entry.txt UTF-8, 1-200 chars, not
whitespace-only -> Valid 1/0. Tie-break after playoff wins: smaller
text (fewer bytes), then earlier receipt.

Candidates scored against the honest gate-time re-cap of the
counted incumbent (Exp-023 rule), R1 board as field evidence:
INC double-click blame (3,2,3,3,2)=13: C2 incident-report register,
  no confession twist; C5 blames the customer, confesses nothing.
  R1 ranked it 1924/2848 -- the re-cap, not the ship sheet, was right.
A1 test-mode confession (3,3,3,3,3)=15 sheet, but duel-refuted:
  both blind judges kept INC over A1 (C2 click contrast and C5
  universality beat the paid-nothing twist). Out.
B1 hardcoded demo-users confession (3,3,3,3,3)=15: C2 the CEO
  getting 'user not found' lands in one read; C3 three fake users
  typed in March, named exactly; C4 9:03 a.m. plus the CEO plus
  40 staff watching; C5 the hardcoded-demo confession is the
  sentence every dev has blurted after a green demo.
C1 stale-cache confession (3,2,3,3,3)=14: C2 softer twist;
  C5-first-diff needs clause (c), margin 0. Out.
H double-click guard confession (3,3,3,3,3)=15 sheet, duel-refuted:
  both judges kept INC (guard explanation costs C2 parse time).
  Same crowded family R1 ranked bottom-third. Out.

DUEL EVIDENCE (CAP-44 harness, 32 duels/pair/judge, seed 501,
two independent blind judges): B1 vs INC -- Judge A (on-call
persona) REPLACE 32/32 Wilson LB 0.8928 deciding C2; Judge B
(lexicographic technician) REPLACE 32/32 Wilson LB 0.8928
deciding C4 (B1 watchers exact: CEO + 40 staff). A1 and H lost
0/32 under both judges. B1 is the only candidate passing the
conjunctive gate: CAP-23 decisive clause (a) family change with
R1 crowding evidence, plus dual-judge duel REPLACE.

The program asserts the gate arithmetic and the scorer row, then
writes the winning line, so repeated runs are byte-identical.
"""

import os

CANDIDATES = {
    "INC": (
        "It survived my one careful click; at 9:04 a.m. our biggest "
        "customer double-clicked Pay, got charged twice, and support "
        "watched it happen live.",
        (3, 2, 3, 3, 2),
    ),
    "A1": (
        "My checkout was still in test mode from my first try; at "
        "10:15 a.m. our first real customer paid nothing for a $499 "
        "order while the founder watched the screen live.",
        (3, 3, 3, 3, 3),
    ),
    "B1": (
        "My demo only ever knew three fake users I typed in March; "
        "at 9:03 a.m. the CEO typed her real email live and got "
        "'user not found' in front of 40 staff.",
        (3, 3, 3, 3, 3),
    ),
    "C1": (
        "My laptop showed the new prices because it never cleared "
        "its cache; at 8:47 a.m. every customer still saw last "
        "month's prices while our boss refreshed the page live.",
        (3, 2, 3, 3, 3),
    ),
    "H": (
        "I clicked Pay once and never added a double-click guard; "
        "at 9:04 a.m. our biggest customer double-clicked it, got "
        "charged $899 twice, and 40 staff watched live.",
        (3, 3, 3, 3, 3),
    ),
}

# Duel outcomes (CAP-44, two independent judges, Wilson LB > 0.50
# required for REPLACE): only B1 replaced the incumbent.
DUEL_REPLACE = {"A1": False, "B1": True, "H": False}


def lexicographic_winner(a, b):
    """Return 'a', 'b', or 'tie' under C1->C5 with much-more clause."""
    first = None
    for i in range(5):
        if a[i] != b[i]:
            first = i
            break
    if first is None:
        return "tie"
    lead = "a" if a[first] > b[first] else "b"
    for j in range(first + 1, 5):
        if abs(a[j] - b[j]) >= 2:
            return "a" if a[j] > b[j] else "b"
    return lead


def main():
    inc_vec = CANDIDATES["INC"][1]
    # Sheet gate: B1 beats the incumbent lexicographically, first
    # difference at C2 (+1), C3/C4 preserved, C5 +1.
    assert lexicographic_winner(CANDIDATES["B1"][1], inc_vec) == "a"
    assert CANDIDATES["B1"][1][1] - inc_vec[1] == 1  # C2 first diff
    assert CANDIDATES["B1"][1][2] >= inc_vec[2]  # C3 preserved
    assert CANDIDATES["B1"][1][3] >= inc_vec[3]  # C4 preserved
    # Duel gate: B1 is the sole dual-judge REPLACE.
    assert DUEL_REPLACE["B1"] and not DUEL_REPLACE["A1"] and not DUEL_REPLACE["H"]
    # Tournament completeness: B1 also beats every non-duelled
    # candidate on the sheet, so no untested rival is left standing.
    # C1 loses at C2 (2 vs 3); A1 and H sheet-tie B1 but lost their
    # duels 0/32 under both judges, so the duel gate eliminates them.
    assert lexicographic_winner(CANDIDATES["B1"][1], CANDIDATES["C1"][1]) == "a"
    assert lexicographic_winner(CANDIDATES["B1"][1], CANDIDATES["A1"][1]) == "tie"
    assert lexicographic_winner(CANDIDATES["B1"][1], CANDIDATES["H"][1]) == "tie"
    # Tie-break exposure: after playoff wins, smaller text wins.
    # B1 (151 bytes) is shorter than both sheet-tied rivals A1
    # (164 bytes) and H (160 bytes), so B1 also wins the byte
    # tie-break against the only candidates it sheet-ties.
    b1_bytes = len(CANDIDATES["B1"][0].encode("utf-8"))
    assert b1_bytes < len(CANDIDATES["A1"][0].encode("utf-8"))
    assert b1_bytes < len(CANDIDATES["H"][0].encode("utf-8"))
    # Family change: B1's mechanism (hardcoded demo users) is not
    # the incumbent's (double-click blame) -- decisive clause (a).
    line = CANDIDATES["B1"][0]
    # Sealed scorer row: UTF-8, 1-200 chars, one line, not blank.
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line and line.strip()
    line.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
