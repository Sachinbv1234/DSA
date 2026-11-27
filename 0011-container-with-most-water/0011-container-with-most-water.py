class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        area=0
        left=0
        right=len(height)-1
        while(left<right):
            if(height[left]<height[right]):
                current_area=height[left]*((right)-(left))
            else:
                current_area=height[right]*((right)-(left))
            if(current_area>area):
                area=current_area
            if(height[left]<height[right]):
                left+=1
            else:
                right-=1
        return (area)



                