class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        m=sm=sum(nums[:k])
        
        for i in range(len(nums)-k):
            sm=sm+nums[k+i]-nums[i]
            if sm>m:
                m=sm
        return m/k
