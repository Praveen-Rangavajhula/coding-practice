class Solution:
    def search(self, nums: List[int], target: int) -> int:

        n = len(nums)
        mid = n // 2 
        right = n - 1
        left = 0 

        if n == 1 and nums[0] == target: 
            return 0
        elif n == 1: 
            return -1

        while left != mid and right != mid: 

            if nums[mid] > target: 
                right = mid 
            
            elif nums[mid] < target: 
                left = mid 
                
            else: 
                return mid 

            mid = left + (right - left + 1) // 2 

        if nums[left] == target: 
            return left
        elif nums[right] == target: 
            return right            

        return -1