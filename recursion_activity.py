# Hands-On Activity: Recursive Array Toolkit
# Name: Jade Philip Gandamon
# Section: BSIT - 2D

def sum_array(numbers):
    """Return the sum of all numbers using recursion."""
    if len(numbers) == 0:          # Base case
        return 0
    return numbers[0] + sum_array(numbers[1:])


def find_largest(numbers):
    """Return the largest number in a nonempty array using recursion.

    Input rule: The array must contain at least one number.
    """
    if len(numbers) == 0:
        raise ValueError("find_largest() requires a nonempty array.")
    if len(numbers) == 1:          # Base case
        return numbers[0]

    largest_of_rest = find_largest(numbers[1:])
    if numbers[0] > largest_of_rest:
        return numbers[0]
    return largest_of_rest


def count_number(numbers, target):
    """Count how many times target appears using recursion."""
    if len(numbers) == 0:          # Base case
        return 0

    current_count = 1 if numbers[0] == target else 0
    return current_count + count_number(numbers[1:], target)


if __name__ == "__main__":
    # 1. Tests for sum_array
    print("1. SUM THE ARRAY")
    print("Empty array:", sum_array([]))
    print("One number:", sum_array([7]))
    print("Positive and negative numbers:", sum_array([4, -2, 8, -5]))

    # 2. Tests for find_largest
    print("\n2. FIND THE LARGEST NUMBER")
    print("One number:", find_largest([9]))
    print("Largest at the beginning:", find_largest([15, 4, 8, 2]))
    print("Largest at the end:", find_largest([-8, -3, -10, -1]))
    print("All negative numbers:", find_largest([-7, -2, -9, -4]))

    # 3. Tests for count_number
    print("\n3. COUNT A CHOSEN NUMBER")
    print("Empty array:", count_number([], 3))
    print("Target appears several times:", count_number([2, 3, 2, 5, 2, 7], 2))
    print("Target does not appear:", count_number([1, 4, 6, 8], 3))

    # Confirm the empty-array input rule for find_largest
    print("\nEmpty-array rule for find_largest:")
    try:
        find_largest([])
    except ValueError as error:
        print(error)
