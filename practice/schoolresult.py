# print("EMPIRES__COMPUTER__SCHOOL__RESUIT") 

stundentname = input("enter student name : ")
stundentclass = input("enter student class : ")
stundentrollnamber = int(input("enter stundent roll namber : "))

englishmark = int(input("enter english mark : "))
gujaratimark = int(input("enter gujarati mark : "))
mathematicsmark = int(input("enter mathematics mark : "))
sciencemark = int(input("enter science mark : "))
hindimark = int(input("enter hindi mark : "))

total = englishmark+gujaratimark+mathematicsmark+sciencemark+hindimark

print("\n____school result____")
print("\nstudent name : ",stundentname)
print("student class : ",stundentclass)
print("student roll namber : ",stundentrollnamber)


print("\nenglish mark :  ",englishmark)
print("gujarati mark : ",gujaratimark)
print("mathematics mark : ",mathematicsmark)
print("science mark : ",sciencemark)
print("hindi mark : ", hindimark)

print("\ntotal marks : ",total)

isPass = englishmark >= 33 and gujaratimark >= 33 and mathematicsmark >= 33 and sciencemark >= 33 and hindimark >= 33 

if(isPass):
    print("\nresult : congratulation you are pass")  
else:
    print("\nresult :  sorry you are fali")

percentage = total/5

print("\npercentage : ",percentage)

if(isPass):
    if(percentage >= 80 ):
        grade = "A+"
        print("\nyour grade is :",grade)
    elif(percentage >= 70 ):
        grade = "A"
        print("\nyour grade is : ",grade)
    elif(percentage >= 60 ):
        grade = "B"
        print("\nyour grade is : ",grade)
    elif(percentage >= 50 ):
        grade = "C"
        print("\nyour grade is : ",grade)
    elif(percentage >= 40 ):
        grade = "D"
        print("\nyour grade is : ",grade) 
else:
        print("\n no grade ")  

if(grade =="A+"):
    print("\nyour gift is scholl beg ")
elif(grade == "A"):
    print("\nyour gift is boll pen ")
elif(grade == "B"):
    print("\nyour gift is pencil box ")
elif(grade == "C"):
    print("\nyour gift is note book")
elif(grade == "D"):
    print("\nyour gift is compass box \n ")    
    





