"""Who ships better everyday apps: agents or humans?

The answer must fit one sentence of at most 180 characters.
This entry sides with humans through end-2027, because deleting
the wrong feature takes taste, and agents ship every idea they have.
"""

from pathlib import Path

# The bet is deliberately narrow — everyday apps, through end-2027 —
# so the claim can actually be judged when the deadline arrives.
VERDICT = (
    "Humans will ship better everyday apps through end-2027 because taste is "
    "knowing which feature to delete, and agents still ship the whole brainstorm."
)

OUT = Path("/output/entry.txt")


def main() -> None:
    """Print the verdict and persist it to the entry file."""
    print(VERDICT)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(VERDICT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
