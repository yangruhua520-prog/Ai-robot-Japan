prices = {
    "视频剪辑": 5000,
    "AI配音": 2000,
    "字幕制作": 1000,
    "图片生成": 3000
}


def show_menu():
    print("\n===== AI服务报价系统 =====")

    for service, price in prices.items():
        print(service, ":", price, "日元")


def calculate(service, quantity):
    price = prices[service]
    total = price * quantity
    return total


def discount(total):
    if total >= 20000:
        return total * 0.8
    elif total >=10000:
        return total *0.9
    else:
        return total


while True:
    show_menu()

    service = input("请输入服务名称：")

    if service not in prices:
        print("没有这个服务，请重新输入")
        continue

    quantity = input("请输入数量：")

    if not quantity.isdigit():
        print("请输入正确的数字")
        continue

    quantity = int(quantity)

    if quantity <= 0:
        print("数量必须大于0")
        continue

    total = calculate(service, quantity)
    final_price = discount(total)

    print("原价：", total, "日元")
    print("折后价格：", final_price, "日元")

    again = input("是否继续报价？(y/n)：")

    if again != "y":
        print("感谢使用！")
        break