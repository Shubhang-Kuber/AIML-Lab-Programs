def f(x): return x * x
x = float(input("Enter starting x (0 to 50): "))
step = float(input("Enter step size: "))
while step > 0 and 0 <= x <= 50:
    best = max([z for z in (x - step, x + step) if 0 <= z <= 50], key=f, default=x)
    if f(best) <= f(x): break
    x = best
print("Maximum x:", round(x, 2))
print("Maximum f(x):", round(f(x), 2))
