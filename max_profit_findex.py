import time
import pandas as pd

def max_crossing_subarray(arr, low, mid, high):
  left_sum = float('-inf')
  total = 0
  max_left = mid
  for i in range(mid, low - 1, -1):
    total += arr[i]
    if total > left_sum:
      left_sum = total
      max_left = i

  right_sum = float('-inf')
  total = 0
  max_right = mid + 1
  for j in range(mid + 1, high + 1):
    total += arr[j]
    if total > right_sum:
      right_sum = total
      max_right = j

  return max_left, max_right, left_sum + right_sum


def max_subarray_dc(arr, low, high):
  if low == high:
    return low, high, arr[low]

  mid = (low + high) // 2
  left_low, left_high, left_sum = max_subarray_dc(arr, low, mid)
  right_low, right_high, right_sum = max_subarray_dc(arr, mid + 1, high)
  cross_low, cross_high, cross_sum = max_crossing_subarray(arr, low, mid, high)

  if left_sum >= right_sum and left_sum >= cross_sum:
    return left_low, left_high, left_sum
  elif right_sum >= left_sum and right_sum >= cross_sum:
    return right_low, right_high, right_sum
  else:
    return cross_low, cross_high, cross_sum


def find_profit_divide_and_conquer(prices):
  if len(prices) < 2:
    return None, None, 0
  # حساب الفروقات اليومية بين الأسعار
  changes = [prices[i] - prices[i - 1] for i in range(1, len(prices))]
  low_idx, high_idx, max_profit = max_subarray_dc(changes, 0, len(changes) - 1)

  if max_profit <= 0:
    return None, None, 0

  # يوم الشراء هو low_idx ويوم البيع هو high_idx + 1
  return low_idx, high_idx + 1, max_profit


# التشغيل والمقارنة باستخدام pandas
df = pd.read_csv('prices.csv')
dates = df['Date'].tolist()
prices = df['Close'].tolist()


print('--- نتائج Divide and Conquer ---')
print(f'Buy day: {dates[buy_dc]} (price: {prices[buy_dc]})')
print(f'sell day: {dates[sell_dc]} (price: {prices[sell_dc]})')
print(f'max price: {profit_dc}')
