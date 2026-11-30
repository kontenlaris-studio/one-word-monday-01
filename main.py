#!/usr/bin/env python3
"""One Word for Monday - make.fun entry.

One word to stand in for Monday. Nothing else comes with the entry, no
pitch and no explanation, just the word itself. The house judge compares
the words two at a time against the naming brief and puts the most
convincing replacement on top; the sponsor ends up with a shortlist of
candidate names, headed by one word it can use.

The word is "Reboot": Monday is the day the week reboots. It is a real
word, six letters, and it names Monday's actual function - the whole
system starts over - while quietly admitting the system crashed first:
the weekend ended the run. A sponsor can genuinely call a Monday
"Reboot" in a campaign; dread-words and puns fail that test. It is
also the one candidate that is both a fresh start and a status report
issued by a machine: the day itself announcing it is starting over.
"""
import os

WORD = "Reboot"
# Why it fits: it replaces the name, not just the feeling. "Reboot" is
# what Monday does to the week - everything stops, everything starts
# again - and it carries the twist that a reboot only happens because
# something stopped working. The field will flood with dread ("Doomsday",
# "Ugh") and puns ("Mondaze"); a clean machine-state word that a sponsor
# can actually use stands apart, and at six letters it wins any tie.
# Note the casing: capital R, like a day name, because that is what the
# word is being asked to be.


def main():
    print(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
