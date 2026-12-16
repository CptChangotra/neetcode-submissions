class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # need to divide the problem into each subsquare
        # check each square for duplicates using the hashmap
        # use indexing (row / 3) * 3 + (col / 3) to get the square

        # use a hashmap for each square idx

        # how to know if a particular index belongs to a square??
        # use separate hash maps for rows, columns and squares respectively.

        # rows[value] = index
        # colulmn[value] = index

        # square[(row, column)] = value

        row = collections.defaultdict(set)
        column = collections.defaultdict(set)
        square = collections.defaultdict(set)

        for r in range(len(board)):
            for c in range(len(board)):
                v = board[r][c]
                if v == ".": continue

                if (v in row[r] or 
                    v in column[c] or 
                    v in square[r//3, c//3]):
                    return False
                else:
                    row[r].add(v)
                    column[c].add(v)
                    square[r//3, c//3].add(v)

        return True