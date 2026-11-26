#https://leetcode.com/problems/contains-duplicate

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        numset = set()
        for num in nums:
            if num in numset:
             return  True 
            numset.add(num)
        return False
        
