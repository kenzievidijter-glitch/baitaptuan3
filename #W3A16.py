#W3A16
#[Rounding]
#Nhập vào một số thực: in ra kết quả làm tròn lên ,tròn xuống, làm tròn tới số nguyên gần nhất (không được sử dụng hàm
#sẵn có của pyton). Các kết quả cách nhau một dấu cách 
n= float(input())
if n>0:
    print(int(n)+1, int(n), int(n+0.5))
else:
    print(int(n), int(n)-1, int(n-0.5))
    