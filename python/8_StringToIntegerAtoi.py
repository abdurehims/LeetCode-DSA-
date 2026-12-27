class Solution:
    def myAtoi(self, s: str) -> int:
        s = s.lstrip()
        if not s:
            return 0

        sign = 1
        if s[0] in "-+":
            if s[0] == "-":
                sign = -1
            s = s[1:]

        digits = {"0": 0, "1": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9}
        num = 0
        for ch in s:
            if ch not in digits:
                break
            num = num * 10 + digits[ch]

        num *= sign
        return max(-(2**31), min(2**31 - 1, num))
