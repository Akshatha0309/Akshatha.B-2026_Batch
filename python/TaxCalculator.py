# -------------------------------
# Employee Salary and Tax Program
# -------------------------------

# Accept Employee Details
employee_name = input("Enter the employee name: ")
employee_id = int(input("Enter the employee ID: "))
employee_salary = float(input("Enter the monthly basic salary: "))
special_allowance = float(input("Enter the monthly special allowance: "))
bonus_percentage = float(input("Enter the bonus percentage: "))

# Calculate Gross Salary
gross_monthly_salary = employee_salary + special_allowance
annual_bonus = (gross_monthly_salary * 12) * (bonus_percentage / 100)
annual_gross_salary = (gross_monthly_salary * 12) + annual_bonus

# Calculate Taxable Income
if annual_gross_salary > 1000000:
    standard_deduction = 50000
    taxable_income = annual_gross_salary - standard_deduction
else:
    standard_deduction = 0
    taxable_income = 0

# Apply Rebates
charity_donation = input("Did the employee make a charity donation? (yes/no): ").lower()
health_or_home_loan = input("Does the employee have a health insurance or home loan? (yes/no): ").lower()

rebate = 0

if charity_donation == "yes":
    rebate += 20000

if health_or_home_loan == "yes":
    rebate += 20000

taxable_income = max(0, taxable_income - rebate)

# Calculate Tax Payable
tax_payable = 0

if taxable_income > 0:
    if taxable_income <= 100000:
        tax_payable = taxable_income * 0.05
    elif taxable_income <= 150000:
        tax_payable = taxable_income * 0.07
    elif taxable_income <= 200000:
        tax_payable = taxable_income * 0.10
    else:
        tax_payable = taxable_income * 0.20

# Calculate Net Income
net_income = annual_gross_salary - tax_payable

# Display Employee Details
print("\n" + "-" * 65)
print(f"{'Employee Name':<25}: {employee_name}")
print(f"{'Employee ID':<25}: {employee_id}")
print("-" * 65)

# Display Salary Details in Table Format
print(f"{'Description':<30}{'Amount (₹)':>20}")
print("-" * 50)
print(f"{'Gross Monthly Salary':<30}{gross_monthly_salary:>20.2f}")
print(f"{'Annual Gross Salary':<30}{annual_gross_salary:>20.2f}")
print(f"{'Taxable Income':<30}{taxable_income:>20.2f}")
print(f"{'Tax Payable':<30}{tax_payable:>20.2f}")
print(f"{'Net Income':<30}{net_income:>20.2f}")
print("-" * 50)