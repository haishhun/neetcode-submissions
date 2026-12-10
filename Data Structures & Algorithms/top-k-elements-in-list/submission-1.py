class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numbers = defaultdict(int)
        for number in nums:
            numbers[number] += 1
            
        return (sorted(numbers.keys(), key=lambda x: numbers[x], reverse=True))[:k]