
#############################################################################*
##*
##*   Function Name :   DisplayEven()
##*   Description :     It is used to prints even numbers
##*   Input :           Integer
##*   Output :          Even Numbers
##*   Author :          Gaurav Singh Rajpurohit
##*   Date :            17/01/2026
##*
#############################################################################*

def DisplayEven(iNo):

    for i in range(1, iNo+1):
        if ((i % 2) == 0):
            print(i, end=' ')
    print()

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter a number : "))

    DisplayEven(iValue)

#? Starter
if __name__ == "__main__":
    main()

#############################################################################*
##*
##*   Test Cases :
##*
##*   Input  :          Enter a number : 10
##*   Output :          2 4 6 8 10
##*  
##*   Input  :          5
##*   Output :          2 4
##*  
#############################################################################*