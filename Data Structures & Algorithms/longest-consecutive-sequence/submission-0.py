class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        result_set = set(nums)
        longest = 0
        for n in nums:
            # check if it is start of a sequence
            if (n-1) not in result_set:
                length = 0
                while (n + length) in result_set:
                    length += 1
                longest = max(length, longest)
        return longest


            


        