class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [0] * len(nums)
        post = [0] * len(nums)
        output = [0] * len(nums)

        for i in range(len(nums)):
            if i == 0:
                pre[i] = 1 * nums[i]
            else:
                pre[i] = pre[i-1] * nums[i]

        for i in range(len(nums)-1, -1, -1):            
            if i == len(nums)-1:
                post[i] = 1 * nums[i]
            else:
                post[i] = post[i+1] * nums[i]
        
        for i in range(len(nums)):
            if i == 0:
                output[i] = 1 * post[i+1]
            elif i == len(nums) - 1:
                output[i] = pre[i-1] * 1
            else:
                output[i] = pre[i-1] * post[i+1]
    
        return output
