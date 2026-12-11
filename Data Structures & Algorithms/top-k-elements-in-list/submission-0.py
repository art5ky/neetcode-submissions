class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        output = []

        keys = set(nums)
        map = dict.fromkeys(keys, 0)

        for num in nums: 
            map[num] += 1
        
        while k > 0:
            top_key = max(map.items(), key=lambda item : item[1])[0]
            output.append(top_key)
            map.pop(top_key)
            k -= 1

        return output

        