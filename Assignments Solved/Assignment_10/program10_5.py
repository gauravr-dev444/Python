
#############################################################################*
##*
##*   Function Name :   DisplayOdd()
##*   Description :     It is used to prints odd numbers
##*   Input :           Integer
##*   Output :          Odd Numbers
##*   Author :          Gaurav Singh Rajpurohit
##*   Date :            17/01/2026
##*
#############################################################################*

def DisplayOdd(iNo):

    for i in range(1, iNo+1):
        if ((i % 2) != 0):
            print(i, end=' ')
    print()

def main():
    iValue = 0
    iRet = 0

    iValue = int(input("Enter a number : "))

    DisplayOdd(iValue)

#? Starter
if __name__ == "__main__":
    main()

#############################################################################*
##*
##*   Test Cases :
##*
##*   Input  :          Enter a number : 10
##*   Output :          1 3 5 7 9
##*  
##*   Input  :          5
##*   Output :          1 3 5
##*  
#############################################################################*