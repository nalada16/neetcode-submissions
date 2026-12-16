# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    MAX_HEIGHT = 0
    def dfs(self, root: Optional[TreeNode]) -> int:
        # find length
        if root == None:
            return 0
        if root.left == None and root.right == None:
            return 1
        
        left_depth = self.dfs(root.left)
        right_depth = self.dfs(root.right)

        self.MAX_HEIGHT = max(self.MAX_HEIGHT, left_depth + right_depth)
        
        return max(left_depth, right_depth) + 1


    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # for each non-leaf: depth(left + right)
        self.dfs(root)
        
        return self.MAX_HEIGHT