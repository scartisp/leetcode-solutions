class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        



        def recur(x, y, letterIndex) -> bool:
            if (y < 0 or y >= len(board)) or (x < 0 or x >= len(board[0])) or (board[y][x] == '#') or board[y][x] != word[letterIndex]:
                return False
            if board[y][x] == word[letterIndex] and letterIndex == len(word)-1:
                board[y][x] = '#'
                return True
            elif board[y][x] == word[letterIndex]:
                visitedLetter = board[y][x]
                board[y][x] = '#'
                nextLetter = letterIndex + 1
                if not (recur(x+1, y, nextLetter) or recur(x-1, y, nextLetter) or recur(x, y+1, nextLetter) or recur(x, y-1, nextLetter)):
                    board[y][x] = visitedLetter
                    return False
                else:
                    return True
            

        for i in range(0, len(board)):
            for j in range(0,len(board[0])):
                if board[i][j] == word[0]:
                    visitedPos = set()
                    if recur(j, i, 0):
                        return True

        return False
