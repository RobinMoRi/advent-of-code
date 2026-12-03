import argparse

from file import FileReader

colors = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}


def instruction_counts(instructions: str):
    counts: dict[str, int] = {}
    for instruction in instructions:
        if instruction not in counts:
            counts[instruction] = 1
        else:
            counts[instruction] += 1
    return counts


def steps_from_instruction(instruction: str):
    steps = {}
    for k, v in colors.items():
        curr_steps = colors[instruction]
        if curr_steps - v >= 0:
            steps[k] = len(colors.keys()) - (curr_steps - v)
        else:
            steps[k] = v - curr_steps
    return dict(sorted(steps.items(), key=lambda item: item[1], reverse=True))


def find_path(instructions: str):
    path = ""
    temp = instructions
    counts = instruction_counts(instructions)
    curr_position = "r"
    count = 0
    while len(temp) > 0:
        steps_from_curr = steps_from_instruction(curr_position)
        print(steps_from_curr)
        for k, v in steps_from_curr.items():
            if k in temp:
                path += k
                temp = temp.replace(k, "", 1)
                curr_position = k
                count += v
                break
    print(path)
    print(count)


def main(path="01.txt"):
    file = FileReader()
    text = file.read(path)
    for line in text:
        find_path(line)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--file", help="filename")
    args = parser.parse_args()
    main(args.file)
