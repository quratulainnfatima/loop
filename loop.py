marks= [78, 85, -5, 92, 67, 100, 88, 45]

for mark in marks:
    if mark>= 0:
        print(mark)

marks=[78, 85, -5, 92, 67, 100, 88, 45]
for mark in marks:
    if mark<0:
        continue
    print(mark)

marks=[78, 85, -5, 92, 67, 100, 88, 45]
for mark in marks:
    if mark<0:
        continue
    if mark==100:
        print("Perfect score found!")
        break
print(mark)