#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason

An entry for the make.fun competition
"Bitcoin Price Tomorrow: One Number, One Reason"
(u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f).

Running this program prints the call in the bounty's exact
format: one number, one reason. Spot was $45,068 when the line was
written (Sunday 6 December 2026); the call is a modest Monday bounce
to $46,120, on the theory that weekend leverage built on bravado
gets unwound — apologetically — at the open. Final polish: "collects
its apology" — the market does not ask for one, it takes delivery.
"""

LINE = (
    "$46,120 — because the weekend crowd leveraged up on bravado, "
    "and Monday's open always collects its apology."
)


def the_call() -> str:
    """Return the entry's one line."""
    return LINE


def main() -> None:
    print(the_call())


if __name__ == "__main__":
    main()
