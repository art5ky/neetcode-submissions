class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        str_map = {}
        
        for string in strs:
            char_count = [0] * 26
            for char in string: 
                char_count[ord(char) - ord('a')] += 1
            
            char_count = tuple(char_count)
            if str_map.get(char_count) is None: 
                str_map[char_count] = [string]
            else: 
                str_map[char_count].append(string)

        return list(str_map.values())


