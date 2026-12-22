class Solution(object):
    def minDeletion(self, s, k):
        freq={}
        for i in s:
            freq[i]=freq.get(i,0)+1
        count=sorted(freq.values())
        if len(count)<=k:
            return 0
        cnt=0
        for i in count[:len(count)-k]:
            cnt+=i
        return cnt

