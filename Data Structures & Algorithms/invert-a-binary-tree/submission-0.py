# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invert(self, root: Optional[TreeNode]):
        if root.left == None and root.right == None:
            return
        temp = TreeNode()
        temp = root.left
        root.left = root.right
        root.right = temp
        return

    def postorder(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root == None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        self.invert(root)
        return


    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        self.postorder(root)
        return root
