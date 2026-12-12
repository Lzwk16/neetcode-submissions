class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        record = {}
        for n in nums:
            if n not in record:
                record[n] = 1
            else:
                return True
        return False
        