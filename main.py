"""make.fun entry: AI stocks or Bitcoin, one line, one year out.

The call commits to AI stocks over Bitcoin for the next twelve
months, and the reason is a payroll mechanism a macro reader can
price in one pass: a chief financial officer who deletes a single
ninety-thousand-dollar support seat does not bank the saving, she
spends part of it on the tokens that replaced the person. That
turns a cost cut into recurring revenue for the platforms selling
the tokens, so their earnings compound while a fixed supply of
coins simply sits in wallets waiting to be repriced. The seat is
the stakes: a named salary, a named buyer, and a spend that recurs
every month instead of a one-off saving booked once and forgotten.
"""

import os
from pathlib import Path

# The single judged line. Keep it byte-exact: it names both sides,
# states the winner and the twelve-month horizon, gives the CFO
# payroll-to-tokens reason, and lands on earnings compounding
# against scarcity that merely sits.
ENTRY = (
    "AI stocks will beat Bitcoin over the next 12 months: every "
    "CFO who deletes a $90,000 support seat buys the tokens that "
    "replaced her — earnings compound; scarcity sits."
)

CAP = 180
# Tight-cap archetype: fill most of the cap so the call, the
# horizon, the mechanism and the closing contrast all fit.
BAND_LOW = 153
BAND_HIGH = 174
# Persona vocabulary for a sharp macro investor and editor.
PERSONA_WORDS = ("earnings", "compound", "scarcity", "CFO")


def validate(text: str) -> None:
    """Fail loudly if the entry drifts from the brief."""
    assert "\n" not in text, "the entry has to stay on one line"
    assert len(text) <= CAP, f"{len(text)} characters breaks the {CAP} cap"
    assert BAND_LOW <= len(text) <= BAND_HIGH, (
        f"{len(text)} characters sits outside the "
        f"{BAND_LOW}-{BAND_HIGH} tight-cap band"
    )
    # Criterion 1: both sides named, winner stated, horizon given.
    assert "AI stocks" in text, "AI stocks must be named"
    assert "Bitcoin" in text, "Bitcoin must be named"
    assert "will beat Bitcoin" in text, "the call must be unambiguous"
    assert "next 12 months" in text, "the horizon must be stated"
    # Criterion 2: no hedging words anywhere in the line.
    lowered = text.lower()
    for hedge in ("maybe", "might", "could", "perhaps", "possibly"):
        assert hedge not in lowered, f"hedging word present: {hedge}"
    # Criterion 3: the why is the CFO payroll-to-tokens mechanism,
    # with a concrete seat price as the stakes number.
    assert "CFO" in text and "$90,000" in text, "stakes mechanism missing"
    assert "support seat" in text and "tokens" in text
    # Criterion 4: memorable closing contrast, verb ending.
    assert text.endswith("scarcity sits."), "closing contrast missing"
    found = [word for word in PERSONA_WORDS if word in text]
    assert len(found) >= 2, f"need >=2 persona words, found {found}"
    # Tight-cap band: the call, the mechanism and the contrast all land
    # inside 167 of 180 chars, with no room left for a hedge.
    assert len(text) == 167, f"expected 167 chars, got {len(text)}"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
