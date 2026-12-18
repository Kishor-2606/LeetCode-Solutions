class Solution(object):
    def minLengthAfterRemovals(self, s):
        cnt=0
        i=0
        while i<len(s):
            if s[i]=='a':
                cnt+=1
            else:
                cnt-=1
            i+=1
        return abs(cnt)