n = 10
guess = input("Double loop at n=10 checks nxn pairs. how many?")
input("Formula one calculation, done. Press Enter to run")
steps = 1
print("  steps =", steps, " -> 0(1 constant time -> steps never change")
input("Loop: one step per item. Press enter to run")
steps = 0
for i in range(n):
    for j in range(n):
        steps += 1
print("  steps =", steps, " -> 0(n) lineartime -> steps grow with n")
input("DoubleLoop: checks every pair. Press enter to run")
steps = 0
for i in range(n):
    for j in range(n):
        steps += 1
print("  steps =", steps, " Your guess:",guess, " -> 0(n^2) quadratic time ")