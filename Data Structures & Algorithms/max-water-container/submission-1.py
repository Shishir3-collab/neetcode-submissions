class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0 
        j = len(heights)-1
        max_area = 0 
        while i<j:
            w = j-i
            h = min(heights[i],heights[j])
            temp_area = w * h
            max_area = max(max_area,temp_area)
            if heights[i]<heights[j]:
                i+=1
            elif heights[i]>heights[j]:
                j-=1
            else:
                i+=1
                j-=1
        return max_area


        