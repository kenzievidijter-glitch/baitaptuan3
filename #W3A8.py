#W3A8
#[Longer string]
#Nhập vào hai chuỗi a, b gồm các chữ cái thường. In ra "True" nếu chuỗi a dài hơn chuỗi b. Ngược lại in ra "False"
a,b= map(str, input().split())
if len(a)>len(b):
    print("True")
else:
    print("False") 
    