class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashSet = {}

        for i,num in enumerate(nums):
            req_num = target-num

            if req_num in hashSet:
                return [hashSet[req_num],i]
            
            hashSet[num]=i

        return []

        

            
            
    
        


            
        