
#############################################################################*
##*
##*   Function Name :   MultiplicationTable()
##*   Description :     It is used to print multiplication table of a number
##*   Input :           Integer
##*   Output :          Multiplication Table
##*   Author :          Gaurav Singh Rajpurohit
##*   Date :            17/01/2026
##*
#############################################################################*

def MultiplicationTable(iNo):
    for i in range(1,11):
        print((iNo * i), end = ' ')

def main():
    iValue = 0
    
    iValue = int(input("Enter number to print multiplication table : "))
    
    MultiplicationTable(iValue)

#? Starter
if __name__ == "__main__":
    main()

#############################################################################*
##*
##*   Test Cases :
##*
##*   Input  :          4
##*   Output :          4 8 12 16 20 24 28 32 36 40
##*  
##*   Input  :          7
##*   Output :          7 14 21 28 35 42 49 56 63 70
##*  
#############################################################################*