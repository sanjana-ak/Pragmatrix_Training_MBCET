#leet 322




# use only operators

# read an amount from user and find min number of notes to repay it from 100,50,20,10,5,2,1 

# eg: 242 can be paid by 5 notes {2notes of 100,2 notes of 20,2}

n= int(input("Enter an amount: "))

c100= n//100   # c100=2 no of 100s
n= n%100        # rem 42

c50= n//50
n= n%50

c20= n//20
n= n%20

c10= n//10
n= n%10

c5= n//5
n= n%5

c2= n//2
n= n%2

c1=n

count= c100+c50+c20+c10+c5+c2+c1

print(count)
