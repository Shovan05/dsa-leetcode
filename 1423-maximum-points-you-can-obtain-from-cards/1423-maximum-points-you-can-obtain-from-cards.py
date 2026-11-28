class Solution:
    def maxScore(self, nums: list[int], k: int) -> int:
        maxi=0
        n=len(nums)
        if len==k:
            return sum(nums)
        lsum=0
        rsum=0
        for i in range(k):
            lsum+=nums[i]
        maxi=lsum
        right_index=n-1
        for i in range (k-1,-1,-1):
            lsum-=nums[i]
            rsum+=nums[right_index]
            maxi=max(maxi,lsum+rsum)
            right_index-=1 
        return maxi

