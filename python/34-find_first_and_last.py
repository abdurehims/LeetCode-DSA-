class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def search(x):
            low, high = 0, len(nums)
            while low < high:
                mid = (low + high) // 2
                if nums[mid] < x:
                    low = mid + 1
                else:
                    high = mid
            return low

        low = search(target)
        high = search(target + 1) - 1
        return [low, high] if low <= high else [-1, -1]
