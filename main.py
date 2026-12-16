"""Save the Oversalted Soup — make.fun entry.

Writes one deterministic rescue plan to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "1. Ladle 1 litre (4 cups) of broth into a jug; freeze it later as "
    "seasoned stock.\n"
    "2. Add 1 litre hot water, 2 small diced potatoes, 2 sliced carrots "
    "and 1 chopped onion. Simmer 12 minutes, until tender.\n"
    "3. Stir in 400g rinsed canned beans; simmer 3 minutes. Taste: if "
    "still harsh, swap another 500ml broth for hot water.\n"
    "4. Finish with 1 tablespoon olive oil, juice of 1/2 lemon, black "
    "pepper and chopped herbs. Serve.\n"
    "Why: removing salty broth and adding unsalted food lowers the salt "
    "in every spoonful; acid and fat soften what remains."
)


def write_entry(path="/output/entry.txt"):
    if not 1 <= len(ENTRY) <= 780 or not ENTRY.strip():
        raise ValueError("entry must be 1-780 characters and not only whitespace")
    if len(ENTRY.split()) > 120:
        raise ValueError("entry must be at most 120 words")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
