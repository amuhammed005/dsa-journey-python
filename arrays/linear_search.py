# print("Python is running successfully!")
from typing import Sequence

numbers = [10, 20, 30, 40, 50]
target = 40

class Solution:
    """
    Collection of search algorithms.

    This class contains implementations of searching algorithms
    commonly used in coding interviews.
    """
    def linear_search(self, numbers: Sequence[int], target: int) -> int:
        """
        Search for a target value using the Linear Search algorithm.

        The algorithm checks every element from left to right until
        the target is found.

        Args:
            numbers:
                A sequence of integers to search.

            target:
                The value to locate.

        Returns:
            The index of the target if found.
            Otherwise returns -1.

        Time Complexity:
            Best Case: O(1)
            Worst Case: O(n)

        Space Complexity:
            O(1)
        """
        for index, value in enumerate(numbers):
            if value == target:
                 return index
        return -1


if __name__=="__main__":
    solution = Solution()
    print(solution.linear_search(numbers, target))
