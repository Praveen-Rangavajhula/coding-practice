class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        seen = defaultdict(int)

        for ch in s: 

            if ch not in seen: 
                seen[ch] += 1 

            elif ch in seen: 
                seen[ch] += 1

        for i, ch in enumerate(s): 
            if seen[ch] == 1: 
                return i 

        return -1

