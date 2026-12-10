class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s_nums = sorted(nums)
        count = 1
        max_s = 0

        if len(s_nums) == 1:
            return 1
        elif len(s_nums) == 0:
            return 0 
        
        for i in range(len(s_nums)-1):
            j = i + 1
            if s_nums[i] + 1 == s_nums[j]:
                count += 1
            elif s_nums[i] == s_nums[j]:
                continue
            else:
                max_s = max(max_s,count)
                count = 1
            
        max_s = max(count,max_s)
        
        return max_s
                


        
        