class Solution(object):
    def firstMatchingIndex(self, s):
        st=0
        end=len(s)-1
        while(st<=end):
            if s[st]==s[end]:
                return st
            else:
                st+=1
                end-=1
        return -1
        