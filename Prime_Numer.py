def main():
    

    No = int(input("Enter The Number :"))

    count = 0

    for i in range (1,No + 1):
        if No %i == 0:
            count = count + 1

    if count == 2:
         print("Number is Prime ")

    else:
         print("Number is Not Prime")

if __name__=="__main__":
    main()