# Orienting Complete Bipartite Graphs to Fight Fire

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

One fixed orientation of the complete bipartite graph with two parts of size 14 allows four firefighters to limit the total burnt to **10** from every starting vertex. The prediction is 11.

The target is [Conjecture 3.11 of the 2015 manuscript](https://arxiv.org/pdf/1506.07338v1#page=13). The proof includes an unbounded gap. The wording in the final journal version needs confirmation.

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` from this directory using Python 3.12 with assertions enabled. The program tests the finite examples. The general conclusions depend on the arguments in the note.

## Review status

AI agents developed the candidate and the checks. The follow-up analysis had access to the proposed argument. Independent human review and priority remain open.
