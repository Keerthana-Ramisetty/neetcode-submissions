class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i=0
        result={}
        for i in range(len(nums)):
            sum=target-nums[i]
            if sum in result:
                return [result[sum],i]
            else:
                result[nums[i]]=i
            i+=1

