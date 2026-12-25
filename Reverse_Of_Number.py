def main():

    No = int(input("Enter The Number :"))

    Reverse  = 0

    while No > 0:
        Digit = No % 10
        Reverse = Reverse * 10 + Digit 
        No = No // 10

    print("Reverse Of Number :",Reverse)

if __name__=="__main__":
    main()
    