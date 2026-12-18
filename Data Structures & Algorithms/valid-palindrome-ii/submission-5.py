class Solution:
    def validPalindrome(self, s: str) -> bool:

        if s == s[::-1]:
            return True
        
        l, r = 0, len(s) - 1 

        while l < r: 

            if s[l] != s[r]:
                break
            
            l, r = l + 1, r - 1

        sLeft = s[:l] + s[l+1:]
        sRight = s[:r] + s[r+1:]

        return sLeft == sLeft[::-1] or sRight == sRight[::-1]

        


