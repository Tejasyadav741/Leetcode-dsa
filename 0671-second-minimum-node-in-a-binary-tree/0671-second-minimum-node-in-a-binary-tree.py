# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def findSecondMinimumValue(self, root):
        if not root:
            return -1

        min_val = root.val

        def dfs(node):
            if not node:
                return -1
            if node.val > min_val:
                return node.val

            left = dfs(node.left)
            right = dfs(node.right)

            if left != -1 and right != -1:
                return left if left < right else right
            return left if left != -1 else right

        return dfs(root)
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        