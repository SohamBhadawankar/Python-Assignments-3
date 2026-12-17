def multiplication(No1,No2):
    Result=No1*No2
    return Result

def main():
    Value1 = int(input("Enter your first number: "))
    Value2 = int(input("Enter your second number "))
    
    Ans=multiplication(Value1, Value2)
    print("multiplication is : ", Ans)

if __name__ == "__main__":
    main()