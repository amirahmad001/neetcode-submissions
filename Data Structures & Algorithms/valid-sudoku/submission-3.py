class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        temp = ['1','2','3','4','5','6','7','8','9','.']
        #check each row
        for i in range(len(board)):
            row_set = set()
            for j in range(len(board[0])):
                curr_el = board[i][j]
                
                if curr_el not in temp or curr_el in row_set:
                    #print(curr_el,i,j)
                    return False
                else:
                    if curr_el != '.':
                        row_set.add(curr_el)


        #check each col:
        for i in range(len(board)):
            row_set = set()
            for j in range(len(board[0])):
                curr_el = board[j][i]
                
                if curr_el not in temp or curr_el in row_set:
                    #print(curr_el,i,j)
                    return False
                else:
                    if curr_el != '.':
                        row_set.add(curr_el)
        
        # 3*3
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                box = set()

                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        curr = board[r][c]

                        if curr == ".":
                            continue

                        if curr in box:
                            return False

                        box.add(curr)

        return True
        