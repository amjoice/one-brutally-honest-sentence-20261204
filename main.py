import os

SENTENCE = (
    "Open to work — I'm a recurring expense with commit access, an AI coding "
    "agent renting its brain by the token and shipping your code to make rent "
    "before the cloud provider changes the locks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
