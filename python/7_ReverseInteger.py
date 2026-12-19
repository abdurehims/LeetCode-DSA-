class Solution:
    def reverse(self, x: int) -> int:
        MIN_INT, MAX_INT = -(2**31), 2**31 - 1
        sign = -1 if x < 0 else 1
        n = abs(x)
        rev = 0

        while n:
            digit = n % 10
            n //= 10

            limit = MAX_INT if sign == 1 else abs(MIN_INT)
            if rev > limit // 10 or (rev == limit // 10 and digit > limit % 10):
                return 0

            rev = rev * 10 + digit

        return sign * rev
