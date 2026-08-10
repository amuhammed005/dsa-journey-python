"""Binary search implementation for ascending-sorted integer lists."""


class BinarySearch:
    """Find the index of a target value in a sorted list."""

    def binary_search(self, nums: list[int], target: int) -> int:
        """
        Return the index of ``target`` in an ascending-sorted list.

        Args:
            nums: An ascending-sorted list of integers to search.
            target: The integer to find in ``nums``.

        Returns:
            The index of ``target`` if it is present; otherwise, ``-1``.

        Time Complexity:
            O(log n)

        Space Complexity:
            O(1)
        """
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1

        return -1


sorted_numbers = sorted([10, 20, 30, 40, 50, 60, 70, 80])
target = 50

if __name__ == "__main__":
    binary_search_solution = BinarySearch()

    print(f"Target index: {binary_search_solution.binary_search(sorted_numbers, target)}")
