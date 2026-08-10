"""Object-oriented brute-force solution for the Two Sum problem."""

class Solution:
    """Find two indices whose values add up to a target."""

    def __init__(self, nums: list[int], target: int) -> None:
        """
        Store the numbers to search and the desired target sum.

        Args:
            nums: A list of integers to search.
            target: The desired sum of two distinct values from ``nums``.
        """
        self.nums = nums
        self.target = target

    def find_indices(self) -> list[int] | None:
        """
        Return the indices of two values whose sum equals the target.

        Returns:
            A list containing the two matching indices, or ``None`` if no matching
            pair is found.

        Time Complexity:
            O(n^2) in the worst case, where n is the length of ``nums``.

        Space Complexity:
            O(1)
        """
        for i in range(len(self.nums) - 1):
            for j in range(i + 1, len(self.nums)):
                if self.nums[i] + self.nums[j] == self.target:
                    return [i, j]

        return None
