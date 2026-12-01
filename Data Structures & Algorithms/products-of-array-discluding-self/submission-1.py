class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        # Approach 2: Prefix and Postfix

        prefix = 1
        n = len(nums)
        res = [1] * n

        # First prefix
        for i in range(n):
            res[i] = prefix 
            prefix *= nums[i]

        postfix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res
            
        