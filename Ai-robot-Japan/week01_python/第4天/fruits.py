fruits=["苹果", "香蕉", "西瓜"]
def show_fruit(fruits):
    for fruit in fruits:
        print("水果",fruit)
show_fruit(fruits)        
def add_fruit(fruits):
    name=input("请输入水果名字；")
    fruits.append(name)
    print("添加成功")
add_fruit(fruits)
show_fruit(fruits)
removing=input("请输入要删除的水果名字：")
if removing in fruits:
    fruits.remove(removing)
    print("删除成功")
else:
    print("水果不在列表中")
show_fruit(fruits)