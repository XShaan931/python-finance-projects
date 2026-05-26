def main():
    bp = float(input("Value of buy price: "))
    sp = float(input("Value of share price: "))
    shares = int(input("Number of shares: "))
    check_profit(bp,sp,shares)
def check_profit(bp,sp,shares):
    (amount) = ((sp-bp)*shares)
    returns = ((sp-bp)/bp)*100
    if amount>0:
        print(f"The Profit is {amount}")
    elif amount<0:
        print(f"The Loss is {abs(amount)}")
    else:
        print("Breakeven")
    print(f"Return:{returns:.2f}%")
main()
