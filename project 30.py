num=input("enter a number")--123
digits=len(num)
total=0
for a in num:
    total+=int(a)**digits
if total==int(num):
    print("armstrong number")
else:
    print("not a armstrong number")