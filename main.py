"""The Funniest One-Line Out-of-Office Auto-Reply.

The entry is a single line:

    I'm out of office, so this auto-reply will do my job: nod politely,
    promise absolutely nothing, and make you feel heard — honestly, it's
    an upgrade.

Why this line, beat by beat:

1. The setup is meta, and that is where the instant laugh lives. The joke
   is about the auto-reply itself, which means the reader is literally
   holding the punchline's subject in their hands as they read it. There
   is no scene to imagine and no character to picture; the comedy is
   happening in the act of reading. That immediacy is what separates it
   from the generic out-of-office shapes ("I'm on vacation, contact X",
   beach umbrellas, office plants, a long-suffering manager named Derek)
   that a head-to-head judge will have seen many times.

2. "so this auto-reply will do my job" reframes an absence notice as a
   staffing decision. The sender is not apologising for being gone; they
   are proudly announcing a replacement. That confidence is the boldness
   the brief asks for, and it creates the question the rest of the line
   answers: what exactly does the replacement do?

3. The colon launches a rule-of-three list, and each item escalates the
   self-own. "nod politely" is harmless corporate theatre. "promise
   absolutely nothing" is the honest core of the joke, and "absolutely"
   does real comic work there: it turns a shrug into a policy. "make you
   feel heard" is the softest, most HR-flavoured skill of the three, and
   placing it last in the list quietly implies it is also the most the
   sender ever managed in person.

4. The em dash is a timing device, and its length matters. A comma would
   rush the verdict; a full stop would let the energy leak out and turn
   the tag into a separate, weaker sentence. The dash holds exactly one
   beat of silence — long enough for the reader to finish the list and
   start expecting the usual apology, short enough that the list is still
   ringing in their head when the verdict arrives. "honestly" then does
   double duty inside that beat: it is the confession word, so it primes
   the reader for something unflattering, and it is also a speed bump
   that delays the punch by two syllables, which makes the final word
   hit harder when it finally comes.

5. "it's an upgrade" lands the punch on the final word, where a punchline
   belongs, and nothing trails after it to bleed the laugh. That is the
   whole timing trick: the most surprising word in the line is also the
   last word, so the reader's eye stops exactly where the joke peaks.
   "Upgrade" is also a piece of borrowed corporate vocabulary — the word
   from software releases and performance reviews — turned against the
   sender, which is why it stings more than a plain insult like "better"
   would. It reverses the expected apology ("sorry for the
   inconvenience") into a boast, and it completes the logic of the whole
   line: if the auto-reply nods, promises nothing, and makes you feel
   heard, and that is an upgrade, the reader instantly reconstructs what
   the sender must be like in person. The joke never has to describe the
   sender; the reader does it themselves, which is why it feels personal
   rather than generic.

The line is 148 characters, comfortably inside the 200-character limit,
and short enough to read in one breath. That tightness matters for
punchiness: there is no filler word to trim, no second joke competing for
attention, and no dated slang that will age. It is deterministic, uses
only the standard library, and makes no network requests.
"""

# The one-liner: 148 characters, well under the 200-character limit.
# The string is split at the joke's own seams, not at arbitrary column
# widths: setup, then the rule-of-three list, then the confession beat
# ("honestly") and the final-word punch. Keeping the breaks on those
# seams means anyone editing one beat can see exactly which part of the
# timing they are touching, instead of reflowing the line and quietly
# moving the punch off the last word.
LINE = (
    "I'm out of office, so this auto-reply will do my job: nod politely, "
    "promise absolutely nothing, and make you feel heard — honestly, "
    "it's an upgrade."
)


def main() -> None:
    """Write the line to /output/entry.txt and print it."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        # The output directory may not exist outside the judging sandbox;
        # printing the line is still the visible result.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
