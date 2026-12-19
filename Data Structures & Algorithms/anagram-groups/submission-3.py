class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}

        for string in strs:
            key = ''.join(sorted(string))
            if key in hash_map:
                hash_map[key].append(string)
            else:
                hash_map[key] = [string]

        return list(hash_map.values())