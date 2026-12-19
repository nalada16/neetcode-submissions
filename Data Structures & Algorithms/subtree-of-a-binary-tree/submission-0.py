# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    # compare subtree, O(m)
    def check_subroot(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot is None and root is None:
            return True
        elif subRoot is None or root is None:
            return False
        
        if subRoot.val != root.val:
            return False

        if self.check_subroot(root.left, subRoot.left) and self.check_subroot(root.right, subRoot.right):
            return True
        return False

    def dfs(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None:
            return False
        if root.val == subRoot.val:
            if self.check_subroot(root, subRoot):
                return True
        if self.dfs(root.left, subRoot) or self.dfs(root.right, subRoot):
            return True
        
        return False

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        return self.dfs(root, subRoot)