# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        if not root:
            return True

        def is_mirror(t1: TreeNode | None, t2: TreeNode | None) -> bool:
            # Both nodes are None -> symmetric at this branch
            if not t1 and not t2:
                return True
            # Only one node is None, or values differ -> not symmetric
            if not t1 or not t2 or t1.val != t2.val:
                return False

            # Compare outer children and inner children
            return is_mirror(t1.left, t2.right) and is_mirror(t1.right, t2.left)

        return is_mirror(root.left, root.right)