class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        hashset = set()
        nums.sort()
        
        for a in range(len(nums) - 2):
            b = a + 1
            c = len(nums) - 1
            while b < c:
                total = nums[a] + nums[b] + nums[c]
                if total == 0:
                    triplet = (nums[a], nums[b], nums[c])
                    #print(hashset)
                    if triplet not in hashset:
                        hashset.add(triplet)
                        output.append(list(triplet))
                    b += 1
                    c -= 1
                elif total < 0:
                    b += 1
                else:
                    c -= 1
                    
        return output