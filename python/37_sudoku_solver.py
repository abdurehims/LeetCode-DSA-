class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        empty_cells: list[tuple[int, int]] = []

        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == ".":
                    empty_cells.append((r, c))
                else:
                    bit = 1 << (int(val) - 1)
                    box = (r // 3) * 3 + (c // 3)
                    rows[r] |= bit
                    cols[c] |= bit
                    boxes[box] |= bit

        def backtrack(idx: int) -> bool:
            if idx == len(empty_cells):
                return True

            r, c = empty_cells[idx]
            box = (r // 3) * 3 + (c // 3)

            for d in range(1, 10):
                bit = 1 << (d - 1)
                if (rows[r] | cols[c] | boxes[box]) & bit:
                    continue

                # Choose
                board[r][c] = str(d)
                rows[r] |= bit
                cols[c] |= bit
                boxes[box] |= bit

                # Explore
                if backtrack(idx + 1):
                    return True

                # Unchoose (backtrack)
                board[r][c] = "."
                rows[r] ^= bit
                cols[c] ^= bit
                boxes[box] ^= bit

            return False

        backtrack(0)
