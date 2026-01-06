class Solution:
    def sumEvenAfterQueries(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        # Calculate initial sum of even numbers
        even_sum = sum(x for x in nums if x % 2 == 0)
        result = []
        
        for val, index in queries:
            # Remove old value from even_sum if it was even
            if nums[index] % 2 == 0:
                even_sum -= nums[index]
            
            # Update the value
            nums[index] += val
            
            # Add new value to even_sum if it's even
            if nums[index] % 2 == 0:
                even_sum += nums[index]
            
            result.append(even_sum)
        
        return result