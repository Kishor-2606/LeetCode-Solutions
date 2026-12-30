class Solution(object):
    def kthDistinct(self, arr, k):
        freq={}
        for i in arr:
            freq[i]=freq.get(i,0)+1
        
        cnt=0
        for i in arr:
            if freq[i]==1:
                cnt+=1
            if freq[i]==1 and cnt==k:
                return i
        return ""