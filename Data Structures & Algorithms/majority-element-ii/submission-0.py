class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:

        from collections import Counter

        n=len(nums)

        result=[]

        freq=Counter(nums)

        for num,val in freq.items():

            if val>n/3:

                result.append(num)


        return result


        