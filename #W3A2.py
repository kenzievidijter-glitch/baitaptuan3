#W3A2:Hoán đổi hai số không sd biến tạm thời
#Sử dụng phép toán XOR bitwise để hoán đổi giá trị của hai biến
a,b= map(int,input("Nhập hai số a và b: ").split())
a=a^b
b=a^b
a=a^b
print(a,b)
