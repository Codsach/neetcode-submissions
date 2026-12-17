class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}
        
        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1
        
        top = sorted(seen.items(), key = lambda x:x[1])

        result = []
        for pair in top[-k:]:
            result.append(pair[0])
        return result
        