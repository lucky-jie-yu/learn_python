#简易银行系统
mean = [0, 0, 0] #存款，负债，
loan = 0 #负债
pay = 0 #每年还款
investment = 0 #投资金额
annual_rate = 0 #年利率
rate = 0 #年利息

#查看资产
def balance():
    global mean
    total = 0
    for i in mean:
        total += i
    print(f"总资产为：{total:.2f}")
    print(f"存款为：{mean[0]:.2f}")
    print(f"理财为：{mean[1]:.2f}")
    print(f"负债为：{mean[2]:.2f}")

#存款
def saving(money):
    global mean
    if money <= 0:
        print("存款金额不能小于等于0！")
        return
    mean[0] += money
    print(f"本次存款{money:.2f}元")
    print(f"当前存款为：{mean[0]:.2f}")

#取款
def drawing(money):
    global mean
    if money <= 0:
        print("取款金额不能小于等于0！")
        return
    if money > mean[0]:
        print("取款金额不能超过当前存款！")
        return
    mean[0] -= money
    print(f"本次取款{money:.2f}元")
    print(f"当前存款{mean[0]:.2f}元")

#计算复利(理财）
# 计算定投预期收益
# 定投收益的计算公式为：M=a(1+x)[-1+(1+x)^n]/x;
# 其中M代表预期收益，a代表每期定投金额，x代表收益率，而n代表定投期数。
# 假设用户每月定投金额为300元，一年也就是3600元，年收益率为15%，
# 定投期限为35年，则可以计算出收益为3600(1+15%)[-1+(1+15%)^35]/15%=3648044元
def fixed_investment(inve, rate, year):
    global mean
    inve = inve * 12 #转化为年投入
    rate = rate / 100  #转成小数，如5转为0.05
    if rate == 0:
        expected = 0
    else:
        expected = inve * (1 + rate) * (pow(1 + rate, year) - 1) / rate
    mean[1] = expected
    print(f"定投的预期收入为：{expected:.2f}")
    return expected

#计算负债
def loan_money(loan, rate, pay, year):
    rate = rate / 100
    if pay < (loan - pay) * rate:
        print("你永远也还不完！")
        mean[2] = loan
        return loan
    if year == 0:
        count = 0
        while loan > 0:
            loan -= pay
            loan *= (1 + rate)
            count += 1
        print(f"将于{count}年后还完贷款！")
        mean[2] = 0
        return 0
    else:
        for _ in range(year):
            loan -= pay
            if loan <= 0:
                loan = 0
                break
            loan *= (1 + rate)
        print(f"在规定{year}年内还款{pay * year}, 还剩{loan:.2f}元贷款")
        mean[2] = loan
        return loan

#未来财务状况
def future(year):
    global investment, annual_rate
    income = fixed_investment(investment, annual_rate, year)
    debt = loan_money(loan, rate, pay, year)
    capital = mean[0] + income - debt
    print(f"在第{year}年有{capital:.3f}元总资产")
#初始化
def init():
    print()
    print('''
    以下为可办理的业务：
    1.查看资产
    2.存款
    3.取款
    4.理财
    5.贷款
    6.预计未来财务状况
    7.退出
    ''')


#主函数
def main():
    global investment, rate, annual_rate,pay, loan
    init()
    while True:
        choice = int(input("请输入要办理的业务："))
        if choice == 1:
            balance()
        elif choice == 2:
            money = float(input("请输入要存入的金额："))
            saving(money)
        elif choice == 3:
            money = float(input("请输入要取出的金额："))
            drawing(money)
        elif choice == 4:
            investment = float(input("请输入每月要投入的钱："))
            annual_rate = float(input("请输入年利率："))
            year = int(input("请输入存入年限："))
            if investment <= 0 or annual_rate <= 0 or year <= 0:
                print("输入有误，请重新输入")
            else:
                fixed_investment(investment, annual_rate, year)
        elif choice == 5:
            loan = float(input("请输入要贷款的金额："))
            rate = float(input("请输入贷款年利息："))
            pay = float(input("请输入每年还款金额："))
            year = int(input("请输入还款年限："))
            if loan <= 0 or rate <= 0 or pay <= 0 or year < 0:
                print("输入有误，请重新输入")
            else:
                loan_money(loan, rate, pay, year)
        elif choice == 6:
            year = int(input("请输入要查询未来多少年的财务状况"))
            future(year)
        elif choice == 7:
            print("欢迎下次光临！再见！")
            break
        else:
            print("输入的指令有误，请重新输入")

if __name__ == "__main__":
    main()