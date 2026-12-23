"""W1-1 停车场收费终端

手动运行：python3 main.py
验收：    python3 check.py
"""

# 收费标准。金额全部用「分」做整数运算，显示时再除以 100
FREE_MINUTES = 15  # 15 分钟以内（含）免费
FIRST_HOUR = 400  # 首小时 4 元
BLOCK_MINUTES = 30  # 首小时之后，每 30 分钟一档
BLOCK_FEE = 150  # 每档 1.5 元
CAP = 1800  # 单次封顶 18 元

# 第 5 步：汇总变量放在循环外面
rides = free_rides = revenue = 0
top_minutes, top_plate = -1, ""

# 第 1 步：外层循环，输入 q 交班
while True:
    plate = input("车牌（输入 q 交班）：")
    if plate == "q":
        break

    # 第 2 步：时间换算
    start_h, start_m = divmod(int(input("入场时间 HHMM：")), 100)
    end_h, end_m = divmod(int(input("出场时间 HHMM：")), 100)
    start_ok = 0 <= start_h < 24 and 0 <= start_m < 60
    end_ok = 0 <= end_h < 24 and 0 <= end_m < 60
    if not (start_ok and end_ok):
        print("时间有误，请重新录入这辆车")
        continue

    start_minutes = start_h * 60 + start_m
    end_minutes = end_h * 60 + end_m
    stay_minutes = end_minutes - start_minutes
    if stay_minutes < 0:
        stay_minutes += 24 * 60  # 跨午夜
    hours, minutes = divmod(stay_minutes, 60)
    print(f"停车 {hours} 小时 {minutes} 分")

    # 第 3 步：算应收
    kind = input("客户类型（n 普通 / m 会员 / s 员工）：")
    if stay_minutes <= FREE_MINUTES:
        fee = 0
    else:
        fee = FIRST_HOUR
        extra_minutes = stay_minutes - 60
        if extra_minutes > 0:
            blocks = -(-extra_minutes // BLOCK_MINUTES)
            fee += blocks * BLOCK_FEE
        if fee > CAP:
            fee = CAP
        if kind == "m":
            fee = fee * 90 // 100
        elif kind == "s":
            fee = 0
    print(f"应收：${fee / 100:.2f}")

    # 第 4 步：收款和找零
    if fee == 0:
        print("免费放行")
    else:
        paid = round(float(input("实收金额：")) * 100)
        while paid < fee:
            print(f"还差 ${(fee - paid) / 100:.2f}，请补足")
            paid += round(float(input("补收金额：")) * 100)
        print(f"找零：${(paid - fee) / 100:.2f}")

    # 第 5 步：更新交班汇总
    rides += 1
    revenue += fee
    if fee == 0:
        free_rides += 1
    if stay_minutes > top_minutes:
        top_minutes = stay_minutes
        top_plate = plate

# 交班汇总
print("=" * 28)
if rides == 0:
    print("本班没有车辆")
else:
    top_hours, top_minutes_left = divmod(top_minutes, 60)
    print(f"车辆数：{rides}")
    print(f"免费放行：{free_rides}")
    print(f"总收入：${revenue / 100:.2f}")
    print(f"平均每车：${revenue / rides / 100:.2f}")
    print(f"最长停车：{top_plate}（{top_hours} 小时 {top_minutes_left} 分）")

