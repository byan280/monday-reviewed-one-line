#!/usr/bin/env python3
"""Print a one-line review of Monday.

The joke is built from separate parts on purpose: the rating, the
subject, and the three clauses of the complaint. Each part can be
retuned on its own, but the program always prints exactly one line.
"""

# The parts of the review. The punchline is the comparison itself:
# Monday is something everyone endures and nobody chose.
RATING = "One star."
SUBJECT = "Monday"
SETUP = "is the week's terms and conditions"
READ = "nobody reads it"
SUFFER = "everybody suffers through it"
CATCH = "nothing works until you accept it"


def build_review():
    """Assemble the review from its parts."""
    clauses = [READ, SUFFER, "and " + CATCH]
    return f"{RATING} {SUBJECT} {SETUP}: " + ", ".join(clauses) + "."


def main():
    """Print the review and nothing else."""
    print(build_review())


if __name__ == "__main__":
    main()
