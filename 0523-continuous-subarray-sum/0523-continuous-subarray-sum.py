class Solution(object):
    def checkSubarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        dict={0:-1}
        total=0
        for i in range(len(nums)):
            total += nums[i]
            remainder = total % k
            if remainder in dict:
                if i-dict[remainder]>=2:
                    return True
            else:
                dict[remainder]=i
        return False
        