monthly_deposit = 50
annual_rate = 0.03
monthly_rate = annual_rate / 12
months = 12

total_saving = 0.0
total_interest = 0.0

print("%-6s %-8s %-10s %-12s" % ("Month", "Deposit", "Interest", "Total Saving"))
print("-" * 40)

for month in range(1, months + 1):
    if month == 1:
        interest = 0.0
    else:
        interest = total_saving * monthly_rate

    total_saving += monthly_deposit + interest
    total_interest += interest

    print(
        "%-6d %-8d %-10.2f %-12.2f"
        % (month, monthly_deposit, interest, total_saving)
    )

print("\nTotal Saving: %.2f" % total_saving)
print("Total Interest Earned: %.2f" % total_interest)