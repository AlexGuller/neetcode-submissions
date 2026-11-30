class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.rows = len(board)
        self.cols = len(board[0])
        def backtrack(board, wordIdx, r, c):
            if wordIdx == len(word):
                return True
            if r < 0 or c < 0 or r >= self.rows or c >= self.cols or board[r][c] != word[wordIdx]:
                return False
            currChar = board[r][c]
            board[r][c] = "#"
            if backtrack(board, wordIdx + 1, r + 1, c) or backtrack(board, wordIdx + 1, r, c + 1) or backtrack(board, wordIdx + 1, r - 1, c) or backtrack(board, wordIdx + 1, r, c - 1):
                return True
            board[r][c] = currChar
            return False
        for r in range(self.rows):
            for c in range(self.cols):
                if backtrack(board, 0, r, c):
                    return True
        return False