class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}

        for string in strs:
            value = ''.join(sorted(string))
            if value in hash_map:
                hash_map[value].append(string)
            else:
                hash_map[value] = [string]
        return list(hash_map.values())