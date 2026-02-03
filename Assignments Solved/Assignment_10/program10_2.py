
#############################################################################*
##*
##*   Function Name :   SummationX()
##*   Description :     It is used to prints sum of N natural numbers
##*   Input :           Integer
##*   Output :          Sum of N natural numbers
##*   Author :          Gaurav Singh Rajpurohit
##*   Date :            17/01/2026
##*
#############################################################################*

def SummationX(iNo):
    iSum = 0
    
    for i in range(1, iNo+1):
        iSum = iSum + i
    return iSum

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter number : "))

    iRet = SummationX(iValue)
    print("Sum of first N Natural Numbers is : ", iRet)

#? Starter
if __name__ == "__main__":
    main()

#############################################################################*
##*
##*   Test Cases :
##*
##*   Input  :          5
##*   Output :          Sum of first N Natural Numbers is :  15
##*  
##*   Input  :          6
##*   Output :          Sum of first N Natural Numbers is :  21
##*  
#############################################################################*