class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        record = {}
        for i in nums:
            if i not in record:
                record[i] = 1
            else:
                record[i] += 1
        sorted_records = dict(sorted(record.items(), key=lambda x: x[1], reverse=True))
        top_k = [k for k, v in list(sorted_records.items())[:k]]
        return top_k
        