#W3A15
#[Xếp loại học lực]
#Nhập vào điểm trung bình của một học sinh và in ra học lực của học sinh đó. Xếp loại học lực theo quy tắc:
#- >= 8.0: Giỏi
#- >= 5.0: Trung bình
#- < 5.0: Yếu
diemTB= float(input())
if diemTB>=8.0:
    print("Giỏi")
elif diemTB>=5.0:
    print("Trung bình")
else:
    print("Yếu")
