password = "123456"

while True:
    user_input = input("请输入密码：")

    if user_input == password:
        print("登录成功！")
        break

    else:
        print("密码错误，请重试！")