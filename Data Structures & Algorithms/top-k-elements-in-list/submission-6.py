class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = [[] for _ in range(len(nums) + 1)]
        freq = dict.fromkeys(set(nums), 0)
        output = []

        for num in nums: 
            freq[num] += 1

        for num, count in freq.items():
            counts[count].append(num)
        
        for count in reversed(counts):
            if count: 
                for num in count:
                    output.append(num)
                    k -= 1
                    if k == 0: 
                        return output



