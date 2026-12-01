class Solution(object):
    def gcd(self,a,b):
        while b:
            a,b=b,a%b
        return a
    def lcm(self,a,b):
        return (a//self.gcd(a,b))*b
    def nthUglyNumber(self,n,a,b,c):
        ab=self.lcm(a,b)
        ac=self.lcm(a,c)
        bc=self.lcm(b,c)
        abc=self.lcm(ab,c)
        left=1
        right=min(a,b,c)*n
        ans=0
        while left<=right:
            mid=(left+right)//2
            cnt=(mid//a)+(mid//b)+(mid//c)
            cnt-=(mid//ab)+(mid//ac)+(mid//bc)
            cnt+=mid//abc
            if cnt>=n:
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return ans