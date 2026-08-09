class Solution():    
    def count_numbers_with_even_digits(self, nums: list[int]) -> int:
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
        for num in nums:
            if len(str(abs(num))) % 2 == 0:
                even_count += 1

        return even_count

if __name__ == "__main__":
    solution = Solution()

    print(solution.even_number_length([7, 234, 44, 18, 56769, 235465758, 3333, 337, 1, 0, 89]))