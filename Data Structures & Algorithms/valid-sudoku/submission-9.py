class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = collections.defaultdict(set)
        col = collections.defaultdict(set)
        box = collections.defaultdict(set)
        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] != '.':
                    if board[r][c] in row[r]:
                        return False
                    if board[r][c] in col[c]:
                        return False
                    if board[r][c] in box[(c // 3) + 3 * (r // 3)]:
                        return False
                    row[r].add(board[r][c])
                    col[c].add(board[r][c])
                    box[(c // 3) + 3 * (r // 3)].add(board[r][c])
        return True