class Solution:
    def maxArea(self, height: List[int]) -> int:    
      leftPointer = 0
      rightPointer = len(height) - 1
      maxWater = 0

      while(leftPointer < rightPointer):
        width = rightPointer - leftPointer
        minHeight = min(height[leftPointer],height[rightPointer])
        currentWaterArea = width * minHeight
        maxWater = max(currentWaterArea,maxWater)

        if height[leftPointer] <= height[rightPointer]:
            leftPointer += 1
        else:    
            rightPointer -= 1
      return maxWater     
