class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        leftPointer = 0
        rightPointer = len(numbers)-1

        while numbers[leftPointer] + numbers[rightPointer] != target:
            currVal = numbers[leftPointer] + numbers[rightPointer]
            if target > currVal:
                leftPointer += 1
            else:
                rightPointer -= 1
        
        return [leftPointer+1, rightPointer+1]
