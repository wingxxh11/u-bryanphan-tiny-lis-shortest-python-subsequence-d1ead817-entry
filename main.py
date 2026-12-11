import os
from bisect import bisect_left


def longest_increasing_subsequence_length(values):
    tails = []
    for value in values:
        position = bisect_left(tails, value)
        if position == len(tails):
            tails.append(value)
        else:
            tails[position] = value
    return len(tails)


def main():
    input_entries = os.listdir("/input")
    input_filename = input_entries[0]
    with open("/input/" + input_filename) as input_file:
        tokens = input_file.read().split()
    numbers = list(map(int, tokens))
    case_count = numbers[0]
    cursor = 1
    answers = []
    for _ in range(case_count):
        case_size = numbers[cursor]
        cursor += 1
        case_values = numbers[cursor:cursor + case_size]
        cursor += case_size
        answers.append(longest_increasing_subsequence_length(case_values))
    output_filename = input_filename[:-2] + "out"
    with open("/output/" + output_filename, "w") as output_file:
        for answer in answers:
            output_file.write(str(answer) + "\n")


main()
