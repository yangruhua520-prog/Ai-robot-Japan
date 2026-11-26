
customers = ["丰田", "索尼", "松下"]

def show_customers():
    for customer in customers:
        print("客户：", customer)

def add_customer():
    name = input("请输入新客户名称：")
    customers.append(name)
    print("添加成功")

def delete_customer():
    name = input("请输入要删除的客户：")
    if name in customers:
        customers.remove(name)
        print("删除成功")
    else:
        print("客户不存在")

while True:
    print("\n===== AI客户管理系统 =====")
    print("1. 查看客户")
    print("2. 添加客户")
    print("3. 删除客户")
    print("4. 客户总数")
    print("5. 退出系统")

    choice = input("请选择功能：")

    if choice == "1":
        show_customers()
    elif choice == "2":
        add_customer()
    elif choice == "3":
        delete_customer()
    elif choice == "4":
        print("客户总数：", len(customers))
    elif choice == "5":
        break
    else:
        print("输入错误")
