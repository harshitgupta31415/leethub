class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        sm=sum(nums[:k])
        m=sm
        print(sm)
        for i in range(len(nums)-k):
            print(f"{nums[i]} {nums[i+k]} {sm+nums[k+i]-nums[i]}")
            sm=sm+nums[k+i]-nums[i]
            m=max(m,sm)
        return m/k
