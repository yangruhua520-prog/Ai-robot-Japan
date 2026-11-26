password = "888888"
attempts = 0

while attempts < 5:
    user_input = input("请输入密码：")

    if user_input == password:
        print("登录成功！")
        break
    else:
        attempts += 1
        print("密码错误！")

        if attempts == 5:
            print("错误次数过多，账户已锁定！")