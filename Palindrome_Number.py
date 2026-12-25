def main():

    No = int(input("Enter The Number :"))
    Temp = No
    Reverse = 0

    while No > 0:
        Digit = No % 10
        Reverse = Reverse * 10 + Digit
        No = No // 10

    if Temp == Reverse:
        print("Number is Palindrome")
    else:
        print("Number is Not Palindrome")

if __name__=="__main__":
        main()
