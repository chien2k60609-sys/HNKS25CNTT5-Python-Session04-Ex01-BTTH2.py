
sum_revenue = 0
target_days = 0

for day in range(1,8):
    revenue = int(input(f"nhập vào doanh thu ngày {day}: "))

    sum_revenue += revenue


    if revenue > 5000000:
        target_days += 1

Average = sum_revenue / 7

print("Tổng doanh thu cả tuần: ",sum_revenue)
print("Doanh thu trung bình mỗi ngày: ",Average)
print("Số ngày đạt doanh thu mục tiêu: ",target_days)

