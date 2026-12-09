# HW11
# 姓名：吳珊 (Alyssa Hope Gowandi)
# 學號：D1477422

# 正式繳交輸入自己的完整學號；試跑可輸入虛構學號 T0123456。
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
for record in records:
    print(record)

print("學號", student_id, "測試一", "R6設定", records[5])

counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    visits = record["visits"]
    raw_orders = record["raw_orders"]

    if raw_orders is None:
        counts["缺漏"] += 1
        print(record["id"], "缺漏")
        continue

    try:
        orders = int(raw_orders)
    except ValueError:
        counts["格式錯誤"] += 1
        print(record["id"], "格式錯誤")
        continue

    if orders < 0 or orders > visits:
        counts["範圍錯誤"] += 1
        print(record["id"], "範圍錯誤")
        continue

    counts["有效"] += 1
    total_visits += visits
    total_orders += orders

    if visits == 0:
        rate = None
    else:
        rate = orders / visits

    print(record["id"], "有效", "兌換次數:", orders, "轉換率:", rate)

if total_visits == 0:
    total_rate = None
else:
    total_rate = total_orders / total_visits

print("四類筆數:", counts)
print("分類合計:", sum(counts.values()))
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("加總轉換率:", total_rate)

records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])

counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    visits = record["visits"]
    raw_orders = record["raw_orders"]

    if raw_orders is None:
        counts["缺漏"] += 1
        print(record["id"], "缺漏")
        continue

    try:
        orders = int(raw_orders)
    except ValueError:
        counts["格式錯誤"] += 1
        print(record["id"], "格式錯誤")
        continue

    if orders < 0 or orders > visits:
        counts["範圍錯誤"] += 1
        print(record["id"], "範圍錯誤")
        continue

    counts["有效"] += 1
    total_visits += visits
    total_orders += orders

    if visits == 0:
        rate = None
    else:
        rate = orders / visits

    print(record["id"], "有效", "兌換次數:", orders, "轉換率:", rate)

if total_visits == 0:
    total_rate = None
else:
    total_rate = total_orders / total_visits

print("四類筆數:", counts)
print("分類合計:", sum(counts.values()))
print("有效總到站人次:", total_visits)
print("有效總兌換次數:", total_orders)
print("加總轉換率:", total_rate)
