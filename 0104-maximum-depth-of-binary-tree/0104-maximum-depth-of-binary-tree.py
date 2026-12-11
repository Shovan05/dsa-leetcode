# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        return self.solve(root)

    def solve(self,node):
        if node==None:
            return 0
        leftHeight=self.solve(node.left)
        rightHeight=self.solve(node.right)
        return 1 + max(leftHeight,rightHeight)
        