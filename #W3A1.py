#W3A1 Viết một chương trình nhập vào một số nguyên n và in ra các chữ số đảo ngược nhau
n= int(input())
daonguoc=0

while n>0:
    chu_so_cuoi= n%10
    daonguoc=daonguoc*10+chu_so_cuoi
    n=n//10
print(daonguoc) 