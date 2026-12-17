class Solution(object):
    def findThePrefixCommonArray(self, A, B):
        freq={}
        score=0
        rtn_ls=[]
        for i in range(len(A)):
            freq[A[i]]=freq.get(A[i],0)+1
            freq[B[i]]=freq.get(B[i],0)+1
            if freq[A[i]]>1:
                score+=1
            if freq[B[i]]>1:
                score+=1
            if A[i]==B[i]:
                score-=1
            rtn_ls.append(score)
        return rtn_ls