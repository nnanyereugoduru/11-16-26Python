# leet code reverse int
# input types are int
'''x = -120
sign = -1 if x < 0 else 1
result = sign * int(str(abs(x))[::-1])
print(f"{result}")'''


# container with the most water

l = [1,8,6,2,5,4,8,3,7]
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
area = 0
for i in range(len(l)):
    for j in range(i + i,len(l)):
        current = min((j-i)*l[i], (j-i) * l[j])
        if current > area:
            area = current
print(area)
## 
x = "12434454252"
c = "".join(c for c in x[::-1])

