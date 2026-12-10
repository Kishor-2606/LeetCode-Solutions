class Solution(object):
    def arrayChange(self, nums, operations):
        dick={}
        k=0
        for i in nums:
            dick[i]=k
            k+=1

        for ls in operations:
            value=dick[ls[0]]
            del dick[ls[0]]
            dick[ls[1]]=value
        
        for key,value in dick.items():
            nums[value]=key
        print(nums)
        return nums