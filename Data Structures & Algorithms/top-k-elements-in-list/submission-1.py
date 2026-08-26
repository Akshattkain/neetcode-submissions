class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for i in nums:
            count[i] += 1
        
        buckets = [[] for _ in range(len(nums) + 1)]
        for num , cnt in count.items():
            buckets[cnt].append(num)
        
        result = []
        for cnt in range(len(buckets)-1, 0, -1):
            for num in buckets[cnt]:
                result.append(num)
                if len(result) == k:
                    return result
        return result

        