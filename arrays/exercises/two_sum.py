class Solution:
    def two_sum(self, nums: list[int], target: int) -> int:
        """
        Return the indices of two values whose sum equals the target.

        Args:
            nums: A list of integers to search.
            target: The desired sum of two values from ``nums``.

        Returns:
            A list containing the two matching indices, or -1 if no matching
            pair is found.

        Time Complexity:
            O(n^2) in the worst case, where n is the length of ``nums``.

        Space Complexity:
            O(1)
        """
        for i in range(len(nums) - 1):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

        return -1

if __name__ == "__main__":
    solution = Solution()
    print(solution.two_sum(nums=[18, 5, 10, 33], target=15))
