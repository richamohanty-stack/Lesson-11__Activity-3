num=int(input("Enter a number: "))
        
sum=0

temporary_variable=num
while temporary_variable>0:
    digit=temporary_variable%10
    sum+=digit**3
    temporary_variable//=10 

if sum==num:
    print(num,"is an Armstrong number")
else:
    print(num,"is not an Armstrong number")