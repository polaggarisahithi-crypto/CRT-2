'''
prefix : The array elements from starting index of the index to up to the current index
Ex: a=[1,2,3,4,5]

prefix[0] = [1]
prefix[1] = [1,2]
prefix[2] = [1,2,3]
prefix[3] = [1,2,3,4]
prefix[4] = [1,2,3,4,5]

prefix sum: 
prefix_sum[0] = 0
prefix_sum[1] = 1
prefix_sum[2] = 3
prefix_sum[3] = 6
prefix_sum[4] = 10

Res = [0,1,3,6,10]
Formula for prefix sum:
prefix[i] = prefix[i-1] + num[i] (i=1)

why prefix is used : 
Suppose, i want to calculate the sum from 2 to 4:
Ex: a=[1,2,3,4,5]
sum(2,4)=[3,4,5] = 3+4+5 = 12

without prefix : Every time we take the sum of every index .......o(n**2)
with prefix: First we find the total sum, and we can easily find the values......o(1)

Formula:
sum(L,R) = prefix[R] - prefix[L-1] 
(or)
sum(L,R) = prefix[R+1] - prefix[L]

Ex: sum(2,4) =[4]-[3]==> 10-6 => 6

Ex: [1,7,3,6,5,6]==>3,6,5=3+6+5=14
[0,1,8,11,17,22]
sum(2,4) = [5]-[2] = 22-8=14

Diff btw:
Sliding Window:                                      prefix Optimization:
1.positive num in the array                         1.Both +ve and -ve num in the array
2.Window size may be fixed or Extend                2.Need Exact Count
also it can shrink

'''
'''
leet code: 724
pivot index:
sum of all leftmost element == sum of all rightmost element

Algorithm:
1. Calculate total sum
2. initial value of left_sum = 0
3. Traverse all the array elements
4. Right_sum = total_sum - left_sum - nums[i]
5. compare left_sum and right_sum
6. return particular index
7. 
'''
from typing import List

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        Total_sum = sum(nums)
        left_sum = 0

        for i in range(len(nums)):
            Right_sum = Total_sum - left_sum - nums[i]
            if left_sum == Right_sum:
                return i
            left_sum += nums[i]
        return -1
# Test the function
obj = Solution()

nums = [1, 7, 3, 6, 5, 6]
print(obj.pivotIndex(nums))

#leetcode: 1732
