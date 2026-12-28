def classifyNumber(n):
  tong = 0
  for i in range(1,n+1):
    if n % i ==0:
      tong = tong + i
  return tong
  if tong == n:
    return 0
  if tong < n:
    return -1
  if tong > n:
    return 1
n = int(input())
print(classifyNumber(n))