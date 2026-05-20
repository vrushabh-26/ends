import statistics
from statistics import mean

returns = []
n = int(input("Enter the number of returns:"))
print("\n")

for i in range(n):
    print(f"Enter the returns: {i}", )
    returns.append(float(input()))

print("User list is ", returns)
risk_rate = float(input("Enter the risk rate: "))

average_return  = mean(returns)
excess_return   = average_return - risk_rate
sd_on_return    = statistics.stdev(returns)
sharpe_ratio    = excess_return / sd_on_return

print("The Sharpe Ratio is:", sharpe_ratio)
print("The average return is:", average_return)
print("The sd_on_return is:", sd_on_return)
print("The excess return is:", excess_return)