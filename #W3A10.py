#W3A10
#[Largest number]
#Nhập vào 4 số nguyên. In ra màn hình số nguyên lớn nhất trong 4 số
a,b,c,d= map(int, input().split())
max=a
if b>max:
    max=b
if c>max:
    max=c
if d>max:
    max=d
print(max)
