class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for s in strs: 
            prefix = str(len(s)) + "#"
            encoded_str += prefix + s 
        return encoded_str

    def decode(self, s: str) -> List[str]:

        decoded_str = []
        l = r = 0 
        while r < len(s): 
            
            if s[r] != '#': 
                r += 1 
            else: 
                offset = int(s[l:r])
                l = r + 1
                r = l + offset
                decoded_str.append(s[l:r])
                l = r
                r = l + 1
            

        return decoded_str
            


