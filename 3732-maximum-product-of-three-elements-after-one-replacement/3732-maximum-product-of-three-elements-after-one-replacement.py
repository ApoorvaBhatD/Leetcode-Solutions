class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1=m2=0
        
        for i in nums:
            x=abs(i)
            if (x>=m1):
                m2=m1
                m1=x
            elif(x>=m2):
                m2=x
        return (abs(m1*m2)*10**5)