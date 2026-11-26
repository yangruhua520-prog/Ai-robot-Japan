
print("====== 视频报价计算器 ======")

# 显示视频类型
print("1. 普通宣传视频：30000日元")
print("2. 招聘视频：50000日元")
print("3. 高级宣传视频：80000日元")
print("4. vip视频： 100000日元")

# 让用户选择视频类型
choice = input("请选择视频类型（1/2/3/4）：")

# 根据选择确定视频价格
if choice == "1":
    video_name = "普通宣传视频"
    price = 30000

elif choice == "2":
    video_name = "招聘视频"
    price = 50000

elif choice == "3":
    video_name = "高级宣传视频"
    price = 80000

elif choice == "4":
    video_name = "vip 视频"
    price = 100000

else:
    video_name = ""
    price = 0
    print("输入错误，请重新运行程序。")

# 如果选择有效，继续计算报价
if price > 0:

    # 输入制作数量
    quantity_text = input("请输入制作数量：")

    # 检查输入是不是数字
    if quantity_text.isdigit():

        quantity = int(quantity_text)

        if quantity > 0:

            # 计算总价格
            total = price * quantity

            # 显示报价结果
            print("==========================")
            print("视频类型：", video_name)
            print("视频单价：", price, "日元")
            print("制作数量：", quantity)
            print("总报价：", total, "日元")
            print("==========================")

        else:
            print("制作数量必须大于 0。")

    else:
        print("请输入正确的数字。")
