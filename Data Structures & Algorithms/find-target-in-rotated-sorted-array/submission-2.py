class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n - 1

        while l < r: 
            mid = l + (r - l) // 2
            if nums[mid] > nums[r]: 
                l = mid + 1
            else: 
                r = mid 

        # We see that l = lowest and l - 1 is the highest
        # We can run another binary search with these as the indices 
        # Overall O(log(n)) TC and O(1) SC 💀 

        zeroIdx = l 
        def idx(num: int) -> int: 
            return (num + zeroIdx) % n 

        def unIdx(num: int) -> int: 
            return (num + n - zeroIdx) % n 

        l, r = 0, n - 1

        while l <= r: 
            mid = l + (r - l) // 2
            cur = nums[idx(mid)]
            if cur > target: 
                r = mid - 1
            elif cur < target:
                l = mid + 1
            else: 
                return idx(mid)

        return -1
