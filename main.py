"""Self-incriminating bug-report subject line entry for make.fun.

The joke: a severity-stamped ticket whose own wording confesses that the
reporter caused the outage, then shamelessly demands an urgent fix.
"""

import os

ENTRY = (
    "CRITICAL: Login broke for everyone after I hard-coded my password "
    "as the only valid one and pushed it to main Friday at 5:58pm "
    "— please fix ASAP"
)
LIMIT = 200


def validate(text, limit=LIMIT):
    """Check the gate rules plus the self-incrimination beats."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= limit, f"entry must be 1-{limit} characters"
    # Severity stamp first, so it reads like a real urgent ticket.
    assert text.startswith("CRITICAL:"), "subject must open with severity"
    # The confession: reporter's own hard-coded personal password.
    assert "I hard-coded my password" in text, "fault must be the reporter's"
    assert "only valid one" in text, "blast radius must be everyone"
    # The reckless act and its Friday-evening timing.
    assert "pushed it to main" in text, "reckless push must be named"
    assert "Friday at 5:58pm" in text, "timing must sting"
    # The shameless demand that lands the punchline.
    assert text.endswith("please fix ASAP"), "must demand an urgent fix"
    # One breath: no sentence break before the confession completes.
    assert text.count(".") == 0, "subject line must stay one breath"
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
