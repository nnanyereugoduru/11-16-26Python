import math

# leet code reverse int
# input types are int
'''x = -120
sign = -1 if x < 0 else 1
result = sign * int(str(abs(x))[::-1])
print(f"{result}")'''


# container with the most water

#l = [1,8,6,2,5,4,8,3,7]
'''area, ind, ind2 = 0, 0, 0
m = l[0]
for i in range(len(l)//2):
    if l[i] > m:
        m = l[i]
        ind = i
for i in range(ind + 1, len(l)):
    current =  min((i-ind) * m,(i-ind) * l[i])
    if current > area:
        area = current
        print(area)
        ind2 = i
print(f"area {area}   {ind2}")'''

# better version
'''area = 0
for i in range(len(l)):
    for j in range(i + 1,len(l)):
        current = min((j-i)*l[i], (j-i) * l[j])
        if current > area:
            area = current
print(area)
## 
x = "12434454252"
c = "".join(c for c in x[::-1])'''

'''num = -345
sign =  -1 if num < 0 else 1
num = abs(num)
num1 = abs(num)
y = 0
count = 0
while num1 > 0:  
    num1 = num1 // 10
    if num1 > 0:
        count += 1 
while num > 0:
    x = num % 10
    num = num // 10
    y += x * (10 ** count)
    count -= 1
print(f"{sign * y}")'''

l = [1,2,3,4,5]
l2 = [1,2,3,4]
l3 = [1,2]

# find odd and even and calculate
#if len(l) % 2 == 1:

'''odd = True if len(l) % 2 == 1 else False
if odd:
    for i in range(0,len(l)-2,2):
        l[i], l[i + 1] = l[i + 1], l[i]
else:
    for i in range(0,len(l)-1,2):
        l[i], l[i + 1] = l[i + 1], l[i]'''

class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        total = 1
        num = abs(n)

        while num > 0:
            print(f"\n{x}")
            print(num)
            print(total)
            if num % 2 == 1:
                total *= x
            x *= x
            num //= 2

        return total if n > 0 else 1/total

print(Solution().myPow(2,9))
#print(math.pow(2,9))


