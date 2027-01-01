# kcal.py —— 食物热量计算器
# 用法：运行后输入食物名字和克数，会算出热量并累计
# 输空行退出

# ① 字典：每 100 克多少大卡
KCAL_PER_100G = {
    "泡芙面包": 285,
    "爱媛果冻橙": 49,
    "奥尔良鸡腿": 188,
}


# ② 函数：给一个食物名和克数，返回热量（查不到就返回 None）
def calc(food, grams):
    if food not in KCAL_PER_100G:
        return None
    return KCAL_PER_100G[food] * grams / 100


# ③ 程序主体
def main():
    print("=== 热量计算器 ===")
    print("可选的：", "、".join(KCAL_PER_100G))
    print("直接回车退出\n")

    total = 0.0          # 累计热量
    count = 0            # 记录几样东西

    while True:
        food = input("食物名称：").strip()

        if food == "":
            break

        if food not in KCAL_PER_100G:
            print(f"「{food}」还没录进表里，先跳过\n")
            continue

        try:
            grams = float(input("摄入量："))
        except ValueError:
            print("请输入数字，比如 150\n")
            continue

        kcal = calc(food, grams)
        total = total + kcal
        count = count + 1

        print(f"  {food} {grams:.0f} 克 ≈ {kcal:.0f} 大卡")
        print(f"  累计：{count} 样，共 {total:.0f} 大卡\n")

    print(f"\n=== 合计 {count} 样，{total:.0f} 大卡 ===")


main()
