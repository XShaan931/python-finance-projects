def main():
    principal = float(input("amount of principal: "))
    rate = float(input("rate of interest: "))
    time = float(input("time period: "))
    simple_interest(principal,rate,time)
def simple_interest(principal, rate,time):
    amount = float(principal*rate*time)/100
    print(f"The simple interest is: {amount} for {int(time)}")
main()
