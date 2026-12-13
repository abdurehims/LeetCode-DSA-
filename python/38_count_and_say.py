class Solution:
    def countAndSay(self, n: int) -> str:
        current = "1"
        for _ in range(n - 1):
            next_term = ""
            prev_char = current[0]
            count = 1

            for ch in current[1:]:
                if ch == prev_char:
                    count += 1
                else:
                    next_term += str(count) + prev_char
                    prev_char = ch
                    count = 1

            next_term += str(count) + prev_char
            current = next_term

        return current