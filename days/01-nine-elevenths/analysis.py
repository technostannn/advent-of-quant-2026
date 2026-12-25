"""Day 1: iterate best responses from the room's published average."""
mean, factor, n = 21.715, 9 / 11, 634
print(f"target = {mean * factor:.2f}")
x = 50.0
for level in range(7):
    print(f"level-{level} pick: {x:5.2f}")
    x *= factor
print("Level 5 thinking lands on 18.3; the Nash answer, 0, was picked by 52 of 634 and missed by 17.8.")
