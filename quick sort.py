def quick_sort(arr):
   if len(arr) <= 1:
      return arr
   m = len(arr) // 2
   partition(arr[:m])
def partition(j = -1):
   for i in range(len(arr) - 1):
      if arr[i] <= arr[-1]:
         j+= 1
         arr[i] , arr[j] = arr[j] , arr[i]
   arr[-1] , arr[j+1] = arr[j+1] , arr[-1]
   return arr

arr = [3,4,6,10,1,7,5]
print(quick_sort(arr))