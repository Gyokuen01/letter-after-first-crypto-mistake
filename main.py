"""Write the letter a friend needs after their first crypto mistake.

A single short letter (under the 700 character cap): it names how the
mistake feels, passes on one honest lesson worth keeping, and leaves the
friend steadier and more willing to keep going.
"""

import os

LETTER = (
    "Hey. I know exactly how this feels \u2014 that sick drop in your stomach "
    "when you realise the money is just gone, and the voice saying you should "
    "have known better. I have sat in that same spot.\n"
    "\n"
    "Here is the one thing I wish someone had told me that night: write down "
    "what happened before the feeling fades. What you clicked, why it felt "
    "safe, what you would check first next time. One page, honest, no excuses.\n"
    "\n"
    "That page is the whole lesson. The money is tuition now, not a verdict "
    "on you. You are not stupid \u2014 you are early, and early stings. Sleep "
    "on it. We will go slow next time, together."
)


def main():
    # Gate guard: the competition refuses entries that are empty, only
    # whitespace, or over the 700 character cap — fail loudly instead of
    # writing a losing entry.
    text = LETTER.strip()
    if not text or len(LETTER) > 700:
        raise SystemExit(f"letter violates gate: {len(LETTER)} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
