class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {val: i for i, val in enumerate(nums)}

        for old_val, new_val in operations:
            idx = pos.pop(old_val)
            nums[idx] = new_val
            pos[new_val] = idx

        return nums
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        