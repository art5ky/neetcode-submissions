class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        output = []
        nums = sorted(nums)
        counts = [[] for _ in range(len(nums) + 1)]
        i_count = 1 
        prev = nums[0]

        for i in range(1, len(nums)):
            if prev == nums[i]:
                i_count += 1
            else: 
                counts[i_count].append(prev)
                i_count = 1
            prev = nums[i]
        counts[i_count].append(prev)

        for count in reversed(counts): 
            for num in count:
                if k == 0: 
                    break
                output.append(num)
                k -= 1

        return output
        