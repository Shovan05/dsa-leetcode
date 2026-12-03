class Solution:
    def canJump(self, nums: list[int]) -> bool:
        if ((len(nums)==1) and (nums[0]==0)):
            return True
        goal = len(nums)-1
        for i in range(len(nums)-2,-1,-1):
            if (i+nums[i]>=goal):
                goal=i
            
        if (nums[0]!=0):
            return goal==0
        
        else:
            return False
        