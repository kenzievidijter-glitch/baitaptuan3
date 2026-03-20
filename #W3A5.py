#W3A5 viêt chương trình chia một số m cho n, kết quả thu được làm tròn lên
import math
m = float(input("Nhập số m: "))
n = float(input("Nhập số n: "))
result = math.ceil(m / n)
print(result)