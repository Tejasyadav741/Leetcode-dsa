# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def findTarget(self, root, k):
        if not root:
            return False

        left_stack = []
        right_stack = []

        curr = root
        while curr:
            left_stack.append(curr)
            curr = curr.left

        curr = root
        while curr:
            right_stack.append(curr)
            curr = curr.right

        while left_stack[-1] is not right_stack[-1]:
            total = left_stack[-1].val + right_stack[-1].val
            if total == k:
                return True
            if total < k:
                node = left_stack.pop().right
                while node:
                    left_stack.append(node)
                    node = node.left
            else:
                node = right_stack.pop().left
                while node:
                    right_stack.append(node)
                    node = node.right

        return False
        """
        :type root: Optional[TreeNode]
        :type k: int
        :rtype: bool
        """
        