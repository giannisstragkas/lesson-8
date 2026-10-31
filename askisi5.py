merchandise = {
    'colors': 10.18,
    'maintanos': 0.22,
    'tsimento': 5.17,
    'cd': 0.05
}
print(merchandise)
rate = float(input('Give rate from (0-5): '))
while rate < 0 or rate > 5:
    rate = float(input('Give rate from (0-5): '))
new_values = {key: value * rate for key, value in merchandise.items()}
print(new_values)