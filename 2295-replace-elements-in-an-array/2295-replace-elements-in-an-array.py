class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for i,j in operations:
            nums[d[i]]=j
            d[j]=d[i]
            del d[i]
        return nums