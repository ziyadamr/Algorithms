# def merge_sort(arr):
#    n = len(arr)
#    if n == 1:
#       return arr
#    m = n // 2
#    arr1 = merge_sort(arr[:m]) 
#    arr2 = merge_sort(arr[m:]) 
#    return merge(arr1,arr2)

# def merge(arr1 , arr2):
#    i , j = 0 , 0
#    merged = []
#    while i < len(arr1) and j < len(arr2):
#       if arr1[i] > arr2[j]:
#          merged.append(arr2[j])
#          j+=1
#       else:
#          merged.append(arr1[i])
#          i+=1
#    while i < len(arr1):
#       merged.append(arr1[i])
#       i+=1
#    while j < len(arr2):
#       merged.append(arr2[j])
#       j+=1
#    return merged

# print(merge_sort([9,19,20,23,1,2,3,4]))

def merge_sort(arr):
   n = len(arr)
   if n > 1: 
      first = merge_sort(arr[:n // 2])
      second = merge_sort(arr[n // 2:])
      return merge(first,second)
   else:
      return arr
def merge(l , r):
   i = 0
   j = 0
   merged = []
   while i < len(l) and j < len(r):
      if l[i] <= r[j]:
         merged.append(l[i])
         i+=1
      elif r[j] <= l[i]:
         merged.append(r[j])
         j+=1
   rest = l[i:] if i < len(l) else r[j:]
   return merged + rest
x = merge_sort([6, 5, 3, 1, 8, 7, 2, 4])
print(x)