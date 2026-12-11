class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        def swap(self, i: int, j: int, s: list[str] = s) -> None:
            s[i], s[j] = s[j], s[i]

        i, j = 0, len(s) - 1

        while i <= j: 
            swap(self, i, j)
            i += 1 
            j -= 1

        return s

