class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        positions = {num: i for i, num in enumerate(nums)}

        for old, new in operations:
            idx = positions[old]

            nums[idx] = new

            positions[new] = idx
            del positions[old]

        return nums