class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        lt=0
        tot=sum(nums)
        for i in range(len(nums)):
            rt=tot-lt-nums[i]
            if rt==lt:
                return i
            lt+=nums[i]
        return -1        

        