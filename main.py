"""Self-incriminating bug-report subject line entry for make.fun."""

import os

ENTRY = "CRITICAL: Login broke for everyone after I hard-coded my password as the only valid one and pushed it to main Friday at 5:58pm — please fix ASAP"


def validate(text, limit=200):
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= limit, f"entry must be 1-{limit} characters"
    # Self-incrimination must be unmistakable: severity, the reporter's own
    # fault (hard-coded personal password), the reckless push, and the
    # Friday-evening timing, plus the shameless demand for an urgent fix.
    for needle in ("CRITICAL", "I hard-coded my password", "pushed it to main", "Friday at 5:58pm", "please fix ASAP"):
        assert needle in text, f"bug line missing {needle!r}"
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
