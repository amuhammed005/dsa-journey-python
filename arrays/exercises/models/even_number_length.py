"""Solution for counting numbers with an even number of digits."""


class Solution:
    """Count integers that have an even number of digits."""

    def __init__(self, nums: list[int]) -> None:
        """
        Store the numbers to search even length.

        Args:
            nums: A list of integers to search.
        """
        self.nums = nums

    def count_numbers_with_even_digits(self) -> int:
        """
        Return the count of integers that contain an even number of digits.

        Args:
            nums: A list of integers to examine.

        Returns:
            The number of integers in `nums` with an even digit count.

        Time Complexity:
            O(n * d), where n is the number of integers and d is the average
            number of digits per integer.

        Space Complexity:
            O(d), due to converting each integer to its string representation.
        """
        even_count = 0
        for num in self.nums:
            if len(str(abs(num))) % 2 == 0:
                even_count += 1

        return even_count