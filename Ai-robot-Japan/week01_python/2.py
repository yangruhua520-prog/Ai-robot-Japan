jobs = {"AI工程师": 3000, "视频剪辑师": 2000, "数据标注员": 1200}
for job, salary in jobs.items():
    print(job, salary)

def calculate_salary(salary,hours):
    total=salary*hours
    return total
def bonus(total):
    if total>=30000:
        final_salary=total*1.1
    else:
        final_salary=total
    return final_salary
job=input("你的工作是：")
hours=int(input("时长是："))
final_salary=bonus(calculate_salary(jobs[job],hours))

print('总工资：', final_salary)

