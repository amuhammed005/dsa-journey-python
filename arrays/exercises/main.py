"""Run examples for the array-exercise solution classes."""

from models.even_number_length import Solution as EvenNumberLengthSolution
from models.richest_customer_wealth import Solution as RichestCustomerWealthSolution
from models.two_sum import Solution as TwoSumSolution


def choose_algorithm() -> int:
    """Display the menu and return a valid algorithm selection."""
    print("1. Even Number Length Solution")
    print("2. Richest Customer Wealth Solution")
    print("3. Two Sum Solution")
    print("0. Enter 0 to exit")

    while True:
        option = input("Choose an algorithm to run: ").strip()
        if option in {"0", "1", "2", "3"}:
            return int(option)

        print("Please enter 0, 1, 2, or 3.")


def get_two_sum_inputs() -> tuple[list[int], int]:
    """Prompt for valid Two Sum inputs, using defaults when requested."""
    default_nums = [18, 5, 10, 33]
    default_target = 51

    print("Provide a list and target for Two Sum.")
    print(f"Press Enter to use the defaults: {default_nums}, target {default_target}.")

    while True:
        raw_nums = input("Enter at least two comma-separated numbers (for example, 1, 2, 3): ").strip()
        if not raw_nums:
            return default_nums, default_target

        try:
            nums = [int(value.strip()) for value in raw_nums.split(",")]
        except ValueError:
            print("Use integers separated by commas, for example: 1, 2, 3.")
            continue

        if len(nums) < 2:
            print("Please enter at least two numbers.")
            continue

        break

    while True:
        raw_target = input("Enter a target value: ").strip()
        try:
            return nums, int(raw_target)
        except ValueError:
            print("The target must be an integer.")


def main() -> None:
    """Run the algorithm selected from the command-line menu."""

    user_input = choose_algorithm()
    match user_input:
        case 1:
            even_number_solution = EvenNumberLengthSolution(nums=[7, 234, 44, 18])
            print(even_number_solution.count_numbers_with_even_digits())
        case 2:
            wealth_solution = RichestCustomerWealthSolution()
            print(wealth_solution.richest_customer_wealth_solution_two([[23, 45, 11], [1000, 2000]]))
        case 3:
            nums, target = get_two_sum_inputs()
            two_sum_solution = TwoSumSolution(nums=nums, target=target)
            print("Chosen list: ", nums)
            print("Chosen target: ", target)
            print(f"Indices: {two_sum_solution.find_indices()}")
        case 0:
            return None



if __name__ == "__main__":
    main()
