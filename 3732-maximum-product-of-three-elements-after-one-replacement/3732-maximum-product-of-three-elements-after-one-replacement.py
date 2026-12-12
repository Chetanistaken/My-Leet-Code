class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest = second = 0

        for num in nums:
            x = abs(num)

            if x >= largest:
                second = largest
                largest = x
            elif x > second:
                second = x

        return largest * second * 100000