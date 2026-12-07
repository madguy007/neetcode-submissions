class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = dict()
        for i in range(len(nums)):
            remain = target - nums[i]
            if remain not in hashmap:
                hashmap[nums[i]] = i
            else:
                return [hashmap[remain],i]
            
                 

                
        
        