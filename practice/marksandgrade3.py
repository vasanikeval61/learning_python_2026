# યુઝર પાસેથી 0 થી 100 સુધીના માર્ક્સ લો.

# 90 થી 100 → Grade A

# 75 થી 89 → Grade B

# 50 થી 74 → Grade C

# 35 થી 49 → Pass

# 0 થી 34 → Fail

#0 થી ઓછા અથવા 100 થી વધુ → Invalid Marks

num = int(input("entar your marks : "))

if (num >= 90):
    print("grade A")
elif (num >= 75):
    print("grade B")
elif(num >= 50):
    print("grade C")
elif(num >= 35):
    print("pass")
elif(num >= 0):
    print("fail")  
elif(num <=0 or num >=100):
    print("invalid marks") 
else:
    print("no grade")        