class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        record = {}
        for i in range(len(strs)):
            text = "".join(sorted(strs[i]))
            if text not in record:
                record[text] = [strs[i]]
            else:
                record[text].append(strs[i])
        return list(record.values())