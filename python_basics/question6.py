import csv

def csv_to_table(file_path):

    with open(file_path, "r") as file:
        reader = csv.reader(file)
        data = list(reader)

    col_widths = []
    num_cols = len(data[0])

    for col in range(num_cols):
        max_len = max(len(row[col]) for row in data)
        col_widths.append(max_len)

    def print_border():
        print("+", end="")
        for w in col_widths:
            print("-" * (w + 2) + "+", end="")
        print()

    print_border()

    for row in data:
        print("|", end="")
        for i, cell in enumerate(row):
            print(" " + cell.ljust(col_widths[i]) + " |", end="")
        print()
        print_border()

file_path = input("Enter CSV file path: ")
csv_to_table(file_path)