class Solution(object):
    def minLights(self, lights):
        n=len(lights)
        diff=[0]*(n+1)
        for i in range(n):
            v=lights[i]
            if v==0:
                continue
            diff[max(0,i-v)]+=1
            diff[min(n,i+v+1)]-=1
        r=0
        active=0
        covered=0
        for i in range(n):
            active+=diff[i]
            if active>0 or i<covered:
                continue
            r+=1
            covered=i+3
        return r
