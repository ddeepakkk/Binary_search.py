class Solution:
    def search(self, nums: List[int], target: int) -> int:

        begin = 0
        end = len(nums) -1 

        while(begin<=end):

            mid = (begin + end) // 2
            if(nums[mid]==target):
                return mid
            elif(nums[mid]>target):
                end = mid - 1
            else:
                begin = mid+1


        return -1 
        



def binary_search(L,K,begin,end):
  if(begin>end):
    return -1

  mid = end + begin // 2

  if(L[mid] == k):
    return mid

  if(L[mid]>k):
    return binary_search(L,K,begin,mid-1)
  else:
    return binary_search(L,K,mid+1,end)
