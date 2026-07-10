from asyncio import Event


class PythonAIFunctions:

    #To print list of sub-fields of AI
    def Subfields():
        print("Sub - fields in AI are:")
        print("Machine Learning")
        print("Deep Learning")
        print("Natural Language Processing")
        print("Computer Vision")
        print("Generative AI")
        print("Robotics")
        print("Speech Processing")
        print("Expert Systems")
        print("Automated Reasoning")

class PythonMathFunctions:

    #To check Odd or Even
    def OddOrEven(number):
        if number % 2 == 0:
            print(f"{number} is even number")
        else:
            print(f"{number} is odd number")

    #To check the Marriage Eligibility
    def MarriageEligibility():
        gender = input("Please enter your gender(M/F): ")
        age = int(input("Please enter your age: "))
        if gender.upper() == "M":
            print(f"Gender entered is Male (M)")
            if age >= 21:
                print(f"Age entered is {age} years old")
                print("Eligible for Marriage")
            else:
                print(f"Age entered is {age} years old")
                print("Not Eligible for Marriage")
        elif gender.upper() == "F":
            print(f"Gender entered is Female (F)")
            if age >= 18:
                print(f"Age entered is {age} years old")
                print("Eligible for Marriage")
            else:
                print(f"Age entered is {age} years old")
                print("Not Eligible for Marriage")
        else:
            print("Enter valid input for Male (M) or Female (S)")

    # calculate the percentage of the 10th mark
    def CalculatePercentage ():
        tam = int(input("Enter Marks for Tamil: "))
        eng = int(input("Enter Marks for English: "))
        mat = int(input("Enter Marks for Mathematics: "))
        sci = int(input("Enter Marks for Science: "))
        ss = int(input("Enter Marks for Social Science: "))
        total = tam + eng + mat + sci + ss
        avg = total/5
        print("-------------------------------------------")
        print("Marks in 10th Standard")
        print("-------------------------------------------")
        print(f"Tamil           : {tam}")
        print(f"English         : {eng}")
        print(f"Mathematics     : {mat}")
        print(f"Science         : {sci}")
        print(f"Social Science  : {ss}")
        print("-------------------------------------------")
        print(f"Total Marks     : {total}")
        print("-------------------------------------------")
        print(f"Percentage      : {avg}%")
        print("-------------------------------------------")

#print area and perimeter of triangle using class and functions
    def areaOfTriangle(Height, Breadth):
        return (Height*Breadth)/2

    def perimeterOfTriangle(side1, side2, side3):
        return side1 + side2 + side3


