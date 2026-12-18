"""日常記帳統計：功能分支第二次提交，為最高支出加入金額驗證。"""

EXPENSES = [
    {"item": "午餐", "amount": 120},
    {"item": "交通儲值", "amount": 300},
    {"item": "零食", "amount": 60},
]


def total_expense(expenses):
    return sum(entry["amount"] for entry in expenses)


def average_expense(expenses):
    if not expenses:
        return 0.0
    return total_expense(expenses) / len(expenses)


def highest_expense(expenses):
    if not expenses:
        return None
    for entry in expenses:
        if type(entry.get("amount")) is not int or entry["amount"] < 0:
            raise ValueError("金額必須是非負整數")
    return max(expenses, key=lambda entry: entry["amount"])


if __name__ == "__main__":
    print(f"總花費：{total_expense(EXPENSES)} 元")
    print(f"平均每筆：{average_expense(EXPENSES):.1f} 元")
    top = highest_expense(EXPENSES)
    print(f"最高支出：{top['item']}（{top['amount']} 元）")
