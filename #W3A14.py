#W3A14
#[Giải phương trình bậc nhất]
#Nhập vào hai số thực a và b của phương trình ax + b = 0. Tìm và in ra nghiệm của phương trình, kết quả làm tròn đến số
#thập phân thứ 2. In ra "Vô nghiệm" hoặc "Vô số nghiệm" trong trường hợp tương ứng
a,b= map(float,input().split())
if a==0 and b==0:
    print("Vô số nghiệm")
elif a==0 and b!=0:
    print("Vô nghiệm")
else:
    x= -b/a
    print(f"{x:.2f}")
