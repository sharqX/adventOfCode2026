def find_number_frequency(filename):
    frequency_map = {}

    with open(filename, "r") as file:
        for line in file:
            number = int(line.strip())
            frequency_map[number] = frequency_map.get(number, 0) + 1

    sorted_numbers = sorted(
        frequency_map.items(),
        key=lambda item: item[1],
        reverse=True
    )

    most_occurring = sorted_numbers[:3]

    least_occurring = sorted_numbers[-3:]

    least_occurring = sorted(
        least_occurring,
        key=lambda item: item[1]
    )

    most_product = 1
    for number, frequency in most_occurring:
        most_product *= number

    least_product = 1
    for number, frequency in least_occurring:
        least_product *= number

    print("\nMost occurring numbers:")
    for number, frequency in most_occurring:
        print(f"Number: {number}, Frequency: {frequency}")

    print("Product of most occurring numbers:", most_product)

    print("\nLeast occurring numbers:")
    for number, frequency in least_occurring:
        print(f"Number: {number}, Frequency: {frequency}")

    print("Product of least occurring numbers:", least_product)


find_number_frequency("input.txt")

