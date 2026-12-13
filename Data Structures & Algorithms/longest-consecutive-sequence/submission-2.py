class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seq_cnt = 0
        unique_nums = sorted(set(nums))
        record = set()
        seq_record = []
        if len(unique_nums) == 0:
            return 0
        for i in range(len(unique_nums)):
            if unique_nums[i] not in record:
                record.add(unique_nums[i])
            if i !=0 and unique_nums[i] - 1 not in record:
                seq_record.append(seq_cnt)
                seq_cnt = 0
            seq_cnt += 1
            if i == len(unique_nums) - 1:
                seq_record.append(seq_cnt)
        return max(seq_record)