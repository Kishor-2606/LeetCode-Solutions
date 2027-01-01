# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        a=1
        b=n
        while a<b:
            mid=a+(b-a)//2
            if isBadVersion(mid):
                b=mid
            else:
                a=mid+1
        return a