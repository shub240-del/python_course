# n=int(input())
# i=1
# while i<=10:
#     print(f"{n}*{i}={n*i}")
#     i+=1
# n=int(input())
# count=0
# i=1
# while i<=n:
#     if n%i==0:
#      print(i)
#      count+=1
#     i+=1
# print(count)
# n=int(input())
# i,factorial=1,1
# while i<=n:
#     factorial*=i
#     i+=1
# print(factorial)

n = int(input())

i = 1
count = 0

while i <= n:
    if n % i == 0:
        count += 1
    i += 1

if count == 2:
    print("Prime")
else:
    print("Not Prime")


    