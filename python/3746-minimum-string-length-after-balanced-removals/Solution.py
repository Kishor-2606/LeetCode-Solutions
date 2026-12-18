class Solution(object):
    def minLengthAfterRemovals(self, s):
        cnt=0
        for i in s:
            if i=='a':
                cnt+=1
            else:
                cnt-=1
        return abs(cnt)