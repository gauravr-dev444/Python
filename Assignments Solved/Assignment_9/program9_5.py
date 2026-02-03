
#############################################################################*
##*
##*   Function Name :   DivisibleX()
##*   Description :     Check whether a number is divisible by 3 & 5
##*   Input :           Integer
##*   Output :          Integer
##*   Author :          Gaurav Singh Rajpurohit
##*   Date :            17/01/2026
##*
#############################################################################*

def DivisibleX(iNo):
    if ((iNo % 3 == 0) and (iNo % 5 == 0)):
        return "Divisible by 3 and 5"

    else:
        return "It is not Divisible by 3 and 5"

def main():
    iRet = 0

    iRet = DivisibleX(15)
    print(iRet)

#? Starter
if __name__ == "__main__":
    main()

#############################################################################*
##*
##*   Test Cases :
##*
##*   Input  :          15
##*   Output :          Divisible by 3 and 5
##*  
#############################################################################*