class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        without = 0
        with_replace = 0

        for char in t:
            if with_replace < len(s) and s[with_replace] == char:
                with_replace += 1

            with_replace = min(len(s), max(with_replace, without+1))

            if without < len(s) and s[without] == char:
                without += 1
        return with_replace == len(s)