class Solution:
    def longestConsecutive(self, arr: List[int]) -> int:
        s=set(arr)
        longest=0

        for num in arr:

            if num-1 not in s:
                current=num
                count=1

                while current+1 in s:

                    count+=1
                    current+=1

                longest=max(longest,count)

        return longest
        