#RECURSION
#1.BASE CONDITION
#2.RECURSIVE CONDITION

#ex program:
def factorial(n):
    if n==1:  #base cndition;
        return 1
    return n*factorial(n-1) #recursive condition;
n=int(input())
res=factorial(n)
print(res)
