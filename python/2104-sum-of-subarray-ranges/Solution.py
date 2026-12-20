class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)

        def total(is_max):
            ans = 0
            st = []
            for r in range(n + 1):
                while st and (r == n or
                              (nums[st[-1]] < nums[r] if is_max
                               else nums[st[-1]] > nums[r])):
                    i = st.pop()
                    left = st[-1] if st else -1
                    ans += nums[i] * (i - left) * (r - i)
                if r < n:
                    st.append(r)
            return ans

        return total(True) - total(False)
        