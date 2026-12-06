class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        max_sum=sum(nums[:k])
        add=max_sum
        i=k
        while(i<len(nums)):
            add=add+nums[i]-nums[i-k]
            max_sum=max(add,max_sum)
            i+=1
        return float(max_sum)/k

