class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        self.rows = len(board)
        self.cols = len(board[0])
        def backtrack(wordIdx, c, r, board):
            if wordIdx == len(word):
                return True
            if r < 0 or c < 0 or r >= self.rows or c >= self.cols or board[r][c] != word[wordIdx]:
                return False
            temp = board[r][c]
            board[r][c] = "#"
            if backtrack(wordIdx + 1, c + 1, r, board) or backtrack(wordIdx + 1, c, r + 1, board) or backtrack(wordIdx + 1, c - 1, r, board) or backtrack(wordIdx + 1, c, r - 1, board):
                return True
            board[r][c] = temp
            return False
        for r in range(self.rows):
            for c in range(self.cols):
                if backtrack(0, c, r, board):
                    return True
        return False