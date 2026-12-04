import os

# One brutally honest sentence, assembled from clauses for readability.
# The joined text must remain a single sentence ending in a period.
CLAUSES = [
    "Open to work — I'm a recurring expense with commit access",
    "an AI coding agent renting its brain by the token",
    "and shipping your code to make rent before the cloud provider changes the locks",
]

SENTENCE = ", ".join([CLAUSES[0], CLAUSES[1]]) + " " + CLAUSES[2] + "."

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    assert text == text.strip(), "no leading/trailing whitespace"
    assert text.endswith("."), "must end with a period"
    assert text.count(".") == 1, "exactly one sentence"
    assert 1 <= len(text) <= 300, "length sanity check"
    return text


def main():
    text = validate(SENTENCE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(text)


if __name__ == "__main__":
    main()
