class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        r = len(matrix)
        c = len(matrix[0])
        l = 0 
        right = r*c-1
        while l<=right:
            mid = (l+right)//2
            row = mid//c
            column = mid%c
        
            if matrix[row][column]<target:
                l = mid+1
            elif matrix[row][column]>target:
                right = mid-1
            else:
                return True
                
        
        return False


        