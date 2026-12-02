print("welcome to tge pattern generator and number analyzer")


print()


print("sekect an option")

print()


while True:


 print("1. Right - Angel Triangle")
 print("2. Pyramid")
 print("3. Left - Angel Triangle") 
 print("4. Analyzer A Rnge Of Numbers .")
 print("5. Exit programm")



 print()
 print()


 a=int(input("Enter Your Choice From 1 to 4 :"))


 if(a==1):
    for i in range(1,6):
        for j in range(i,0,-1):
            print("*",end="")
        print()



 elif(a==2):
    n=int(input("Enter Number of Rows :"))
    for i in range(1,n):
        for s in range(i,n-1):
            print(" ",end=" ")
        for j in range(2* i-1):
            print("*",end=" ")
        print()
    
        


 elif(a==3):
    for i in range(1,6):
        for s in range(i,5):
            print(" ",end=" ")
        for j in range(i,0,-1):
            print("*",end=" ")
        print() 


 elif(a==4):
    num1=int(input("Enter Starting Number :"))
    num2=int(input("Enter Ending Number ;"))


    for i in range(num1,num2+1):
        if i%2==0:
            print(f"{i} is even number")
        else:
            print(f"{i} is odd number")

 elif(a==5):
     break

 else:
     print("Invalid Choice ")


