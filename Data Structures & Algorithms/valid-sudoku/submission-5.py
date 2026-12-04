class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

      
        for row in range(9):
            seen_row = {}
            for col in range(9):
                cell = board[row][col]
                if cell != ".":
                    if cell not in seen_row:
                        seen_row[cell] = True
                    else:
                        return False
        
        for col in range(9):
            seen_col = {}
            for row in range(9):
                cell = board[row][col]
                if cell != ".":
                    if cell not in seen_col:
                        seen_col[cell] = True
                    else:
                        return False

        for r0 in (0,3,6):
            for c0 in (0,3,6):
                seen_box = {}
                for row in range(r0,r0 + 3):
                    for col in range(c0, c0+3):
                        cell = board[row][col]
                        if cell != ".":
                            if cell not in seen_box:
                                seen_box[cell] = True
                            else:
                                return False
        
        return True

            
                
        

        
        