
import collections

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ro = collections.defaultdict(set)
        co = collections.defaultdict(set)
        square = collections.defaultdict(set)

        for r in range(9):
            for c in range(9):

                if board[r][c] == ".":
                    continue

                box = (r // 3, c // 3)
                val = board[r][c]

                if val in ro[r] or val in co[c] or val in square[box]:
                    return False

                ro[r].add(val)
                co[c].add(val)
                square[box].add(val)

        return True



        
        