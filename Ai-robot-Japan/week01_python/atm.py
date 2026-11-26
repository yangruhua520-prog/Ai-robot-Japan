balance = 10000

while True:
    print("===== ATM =====")
    print("1. 查询余额")
    print("2. 存钱")
    print("3. 取钱")
    print("4. 退出")

    choice = input("请选择功能：")

    if choice == "1":
        print("余额：", balance)

    elif choice == "2":
        money = int(input("存入金额："))
        if money > 0:
            balance += money
            print("存款成功")
        else:
            print("金额必须大于0")

    elif choice == "3":
        money = int(input("取款金额："))
        if 0 < money <= balance:
            balance -= money
            print("取款成功")
        else:
            print("金额无效或余额不足")

    elif choice == "4":
        print("感谢使用")
        break

    else:
        print("无效选项")