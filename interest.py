# Calculate compound interest

principal = 1000
rate = 0.05
total_years = 5
year = 1
total = principal

while year <= total_years:
  total = total * (1 + rate)
  #print(f'Year {year}: Total amount = {total}')
  print(f"{year:>3d} {'$' + f'{total:,.2f}':>12}")
  year += 1

# f-strings allow for prettier output
print(f'\nPrincipal amount = {principal:,.2f}')
print(f'Total interest after {total_years} years = {total - principal:,.2f}')
print(f'Total amount after {total_years} years = {total:,.2f}')

expected_total = principal * (1 + rate) ** total_years
print(f'\nExpected total amount = {expected_total:,.2f}')

print(f'Check: total == expected_total -> {total == expected_total}\n')