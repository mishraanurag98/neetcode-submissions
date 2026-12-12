class Solution:
    def isValidSudoku(self, matrix: List[List[str]]) -> bool:
        num_of_rows=len(matrix)
        num_of_cols=len(matrix[0])

        rows=[]
        cols=[]
        boxes=[]

        for _ in range(len(matrix)):

            rows.append(set())
            cols.append(set())
            boxes.append(set())

        for i in range(num_of_rows):

            for j in range(num_of_cols):

                num=matrix[i][j]

                if num==".":

                    continue

                box_index=(i//3)*3+(j//3)


                if (num in rows[i] or num in cols[j] or num in boxes[box_index]):

                    return False


                rows[i].add(num)
                cols[j].add(num)
                boxes[box_index].add(num)


        return True
        