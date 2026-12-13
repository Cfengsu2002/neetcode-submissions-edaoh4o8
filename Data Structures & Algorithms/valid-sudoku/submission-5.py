class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # fixed x
        # target time complexity:O(n^2)
        #target space complexity:O(n^2)
        for y in range(9):
            visited=set()
            for x in range(9):
                if board[y][x]=='.':
                    continue
                if(board[y][x] in visited):
                    return False
                visited.add(board[y][x])


        for x in range(9):
            visited = set()
            for y in range(9):
                if board[y][x]=='.':
                    continue
                if(board[y][x] in visited):
                    return False
                visited.add(board[y][x])
        
        box_check=defaultdict(set)
        for y in range(9):
            for x in range(9):
                if board[y][x]=='.':
                    continue
                if board[y][x] in box_check[(y//3, x//3)]:
                    return False
                box_check[(y//3, x//3)].add(board[y][x])
        return True
                