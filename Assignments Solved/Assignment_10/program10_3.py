
#############################################################################*
##*
##*   Function Name :   FactorialX()
##*   Description :     It is used to prints factorial of a number
##*   Input :           Integer
##*   Output :          Factorial
##*   Author :          Gaurav Singh Rajpurohit
##*   Date :            17/01/2026
##*
#############################################################################*

def FactorialX(iNo):
    iFact = 1

    for i in range(1, iNo+1):
        iFact = iFact * i
    return iFact

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter a number : "))

    iRet = FactorialX(iValue)
    print("Factorial of the number is : ", iRet)

#? Starter
if __name__ == "__main__":
    main()

#############################################################################*
##*
##*   Test Cases :
##*
##*   Input  :          Enter a number : 5
##*   Output :          Factorial of the number is :  120
##*  
##*   Input  :          6
##*   Output :          Factorial of the number is :  720
##*  
#############################################################################*