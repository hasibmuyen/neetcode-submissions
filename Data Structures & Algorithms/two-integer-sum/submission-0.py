class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_checked = {}

        for i, n in enumerate(nums):
            diff = target - n
            
            if diff not in nums_checked:
                nums_checked[n] = i
            else:
                return [nums_checked[diff], i]
        
        return