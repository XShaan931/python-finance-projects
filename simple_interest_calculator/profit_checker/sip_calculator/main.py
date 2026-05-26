def main():
    sip = float(input("monthly SIP amount: "))
    rate = float(input("annual return rate:  "))
    years = int(input("time period: "))
    sip_return(sip,rate,years)
def sip_return(sip,rate,years):
    corpus = 0
    monthly_rate=(rate/100/12)
    total_invested = sip*years*12
    print(f"The amount invested {total_invested}")
    for _ in range(years*12):
     corpus = (corpus+sip)*(1+monthly_rate)
    print(f"the final amount is {corpus:.2f}")
    print(f"gains:{float(corpus-total_invested):.2f}")
main()
