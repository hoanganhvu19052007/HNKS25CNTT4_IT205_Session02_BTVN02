print(" --- BLOOD DONOR SCREENING SYSTEM -")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age > 18 or donor_weight > 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")


# 2. Dò luồng logic với tuổi 16 và cân nặng 55
# Điều kiện tuổi: 16 không đạt đủ trên 18 
# Điều kiện cân nặng: 55 lớn hơn 50 
# Biểu thức dùng or, nên chỉ cần một điều kiện đúng là toàn bộ biểu thức đúng.

# 3. Giải thích sự khác nhau giữa and và or
# and: tất cả điều kiện phải đúng 
# or: chỉ cần một điều kiện đúng 