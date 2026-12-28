
monthly_deposit = 50
months = 12
total_saving =0
for month in range(1,months+1):
    total_saving += monthly_deposit
    print(f"Month{month} =  :{total_saving}")