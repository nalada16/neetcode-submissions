# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    balanced = True
    def dfs(self, root: Optional[TreeNode]) -> int:
        if self.balanced is False:
            return 0
        if root is None:
            return 0
        
        left_h = self.dfs(root.left)
        right_h = self.dfs(root.right)

        if abs(left_h - right_h) > 1:
            self.balanced = False

        return max(left_h, right_h) + 1


    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.dfs(root)
        return self.balanced