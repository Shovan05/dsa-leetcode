class Solution {
    public boolean canJump(int[] nums) {
        if ((nums.length==1) && (nums[0]==0)){
            return true;
        }
        int goal = nums.length-1;
        for (int i=nums.length-2;i>-1;i--){
            if (i+nums[i]>=goal){
                goal=i;
            }
        }
        if (nums[0]!=0){
            return goal==0;
        }
        else{
            return false;
        }
    }
}