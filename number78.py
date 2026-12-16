#制作一个简单的任务清单程序
#1.添加任务 2.展示任务清单  3.主程序
task = []
#1.添加任务
def add_task(t):
    task.append(t)
    print("添加任务成功！")

#2.展示任务清单
def show_task():
    if not task:
        print("任务清单为空！")
    else:
        print("任务清单如下：")
        for index, t in enumerate(task, start = 1): #输出下标从1开始
            print(f"{index}   {t}")

#主程序
def main():
    print("""业务列表
    1.添加任务
    2.查看任务
    3.退出程序
    """)
    while True:
        choice = input("请输入需要的业务代号：")
        if choice == "1":
            t = input("请输入任务：")
            add_task(t)
        elif choice == "2":
            show_task()
        elif choice == "3":
            print("欢迎下次光临，再见！")
            break
        else:
            print("输入有误，请重新输入！")

if __name__ == "__main__":
    main()
