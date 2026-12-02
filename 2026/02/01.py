import argparse

from file import FileReader

colors = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def find_steps(instructions: str):
    prev = 1
    steps = 0
    for curr in instructions:
        curr_steps = colors[curr]
        if curr_steps - prev <= 0:
            steps += len(colors.keys()) - (prev - curr_steps)
        else:
            steps += curr_steps - prev
        prev = curr_steps

    return steps


def main(path="01.txt"):
    file = FileReader()
    text = file.read(path)
    for line in text:
        steps = find_steps(line)
        print(f"Steps: {steps}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--file", help="filename")
    args = parser.parse_args()
    main(args.file)
