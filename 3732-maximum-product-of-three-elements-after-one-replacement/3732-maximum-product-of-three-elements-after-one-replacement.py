class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n=len(nums)
        m1 = abs(nums[0]*nums[n-1])
        m2 = abs(nums[0]*nums[1])
        m3 = abs(nums[n-1]*nums[n-2])

        m = max(m1, m2, m3)

        return m * 10**5