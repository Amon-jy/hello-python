# kcal.py —— 食物营养计算器
# 用法：运行后输入食物名字和克数，算出热量和三大营养素并累计
# 输空行退出

# ① 字典：每 100 克的营养成分（单位：大卡 / 克）
FOODS = {
    "泡芙面包":   {"kcal": 285, "protein": 6.0,  "carb": 40.0, "fat": 12.0},
    "爱媛果冻橙": {"kcal": 49,  "protein": 0.9,  "carb": 11.0, "fat": 0.2},
    "奥尔良鸡腿": {"kcal": 188, "protein": 18.0, "carb": 3.0,  "fat": 12.0},
}

# 要算的项 + 显示用的名字和单位
KEYS  = ["kcal", "protein", "carb", "fat"]
NAMES = {"kcal": "热量", "protein": "蛋白质", "carb": "碳水", "fat": "脂肪"}
UNITS = {"kcal": "大卡", "protein": "克", "carb": "克", "fat": "克"}


# ② 函数：食物名 + 克数 → 四项数值的字典（查不到或克数不合法返回 None）
def calc(food, grams):
    if food not in FOODS:
        return None
    if grams <= 0:
        return None
    per100 = FOODS[food]
    result = {}
    for key in KEYS:
        result[key] = per100[key] * grams / 100
    return result


# ③ 程序主体
def main():
    print("=== 食物营养计算器 ===")
    print("可选的：", "、".join(FOODS))
    print("直接回车退出\n")

    total = {key: 0.0 for key in KEYS}
    count = 0

    while True:
        food = input("食物名称：").strip()
        if food == "":
            break

        if food not in FOODS:
            print(f"「{food}」还没录进表里，先跳过\n")
            continue

        try:
            grams = float(input("摄入量（克）："))
        except ValueError:
            print("请输入数字，比如 150\n")
            continue

        if grams <= 0:
            print("克数要大于 0\n")
            continue

        result = calc(food, grams)
        for key in KEYS:
            total[key] = total[key] + result[key]
        count = count + 1

        detail = "  ".join(f"{NAMES[k]} {result[k]:.1f}{UNITS[k]}" for k in KEYS)
        print(f"  {food} {grams:.0f} 克 → {detail}")
        print(f"  累计：{count} 样，共 {total['kcal']:.0f} 大卡\n")

    print(f"\n=== 合计 {count} 样 ===")
    for key in KEYS:
        print(f"  {NAMES[key]}：{total[key]:.1f}{UNITS[key]}")


main()
