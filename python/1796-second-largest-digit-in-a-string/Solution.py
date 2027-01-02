class Solution(object):
    def secondHighest(self, s):
        nums=set()
        for i in s:
            if i in "1234567890":
                nums.add(int(i))
        nm=sorted(nums)
        if len(nm)>=2:
            return nm[-2]
        else:
            return -1