class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        ans = 0
        stack = []

        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] >= nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans -= nums[mid] * (mid - left) * (i - mid)
            if i < n:
                stack.append(i)

    
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] <= nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                ans += nums[mid] * (mid - left) * (i - mid)
            if i < n:
                stack.append(i)

        return ans
        """
        :type nums: List[int]
        :rtype: int
        """
        