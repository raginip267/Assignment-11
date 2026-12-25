def main():

    No = int(input("Enter The Number :"))

    count = 0

    while No > 0:
         No = No // 10
         count = count + 1 

    print("Count of digits :",count)

if __name__=="__main__":
    main()
    