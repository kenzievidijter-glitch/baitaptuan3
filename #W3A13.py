#W3A13
#[Tính tiền điện]
#Nhập vào số kWh điện tiêu thụ. Tính tiền điện theo các bậc sau:
#- 0-50 kWh: 1500đ/kWh
#- 51-100 kWh: 2000đ/kWh
#- 100 kWh: 3000đ/kWh
so_dien= int(input())
if so_dien<=50:
    tien_dien= so_dien*1500
elif so_dien<=100:
    tien_dien= 50*1500+(so_dien-50)*2000
else:
    tien_dien= 50*1500+50*2000+(so_dien-100)*3000
print(tien_dien)
