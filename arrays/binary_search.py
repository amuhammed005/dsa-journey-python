class Solution:
    def binary_search(nums: list[int], target: int)->int:
        """
        
        """
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = (low + high) // 2

            if mid > target:
                high = mid - 1
            elif mid < target:
                low = mid - 1
            else:
                return nums[mid]
        return -1


nums = [10, 20, 30, 40, 50, 60, 70, 80]
target = 20

if __name__ == "__main__":
    solution = Solution()

    print(f"Target index: {solution.binary_search(nums, target)}")