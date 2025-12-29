from scipy import stats

y = [1000,1800, 1100, 1200, 2100, 1400, 2000, 1600, 1700, 1050, 1900, 1500, 1300] #dependent
x = [70, 110, 65, 75, 155, 90, 180, 115, 100, 40, 175, 78, 75] #independent

slope, intercept, r, p, std_err = stats.linregress(x, y)

print(intercept)
print(slope)