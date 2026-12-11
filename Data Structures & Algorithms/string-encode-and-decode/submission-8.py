class Solution:

    def encode(self, strs: List[str]) -> str:
        encoding = ""
        for string in strs: 
            encoding += str(len(string)) + "#" + string

        return encoding



    def decode(self, s: str) -> List[str]:
        strs, i = [], 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            str_len = int(s[i:j])
            strs.append(s[j + 1: j + str_len + 1])
            i = j + str_len + 1
                
        return strs
