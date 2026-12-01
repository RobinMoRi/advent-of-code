import argparse

from file import FileReader


def frequency_counter(items: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for item in items:
        if not item.isdigit():
            continue
        if item not in counts:
            counts[item] = 1
        else:
            counts[item] += 1
    return counts


def multiply(numbers: list[int]) -> int:
    result = 1
    for number in numbers:
        result *= number
    return result


def main(path="01.txt"):
    file = FileReader()
    text = file.read(path)
    counts = frequency_counter(text)

    print(counts)
    sorted_counts = [
        int(k) for k, _ in sorted(counts.items(), key=lambda item: item[1])
    ]
    print(sorted_counts[3:])
    print(multiply(sorted_counts[3:]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--file", help="filename")
    args = parser.parse_args()
    main(args.file)
