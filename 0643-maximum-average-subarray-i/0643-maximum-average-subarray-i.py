class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sm=sum(nums[:k])
        m=sm
        for i in range(len(nums)-k):
            sm=sm+nums[k+i]-nums[i]
            if sm>m:
                m=sm
        return m/k
