total_revenue = 0
count_day = 0

for i in range (1, 8):
    revenue = int(input(f"Nhập doanh thu ngày {i}:  "))
    if revenue > 5000000:
        count_day += 1
    total_revenue += revenue
avg_revenue = total_revenue / 7

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tổng doanh thu cả tuần: ", total_revenue)
print("Doanh thu trung bình mỗi ngày: ", avg_revenue)


print("Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND):",count_day )
