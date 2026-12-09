class masterFunctions():
    def subfields():
        print("Sub-fields in AI are:")
        fields = [
            "Machine Learning",
            "Neural Networks",
            "Vision",
            "Robotics",
            "Speech Processing",
            "Natural Language Processing"
        ]
        for field in fields:
            print(field)

    def OddEven():
        num = int(input("Enter a number:"))
        if num % 2 == 0:
            print(num, "is Even number")
        else:
            print(num, "is Odd number")

    def Eligible():
        gender = input("Your Gender:")
        age = int(input("Your Age:"))

        if (gender == "Male" and age >= 21) or (gender == "Female" and age >= 18):
            print("ELIGIBLE")
        else:
            print("NOT ELIGIBLE")

    def percentage():
        sub1 = int(input("Subject1: "))
        sub2 = int(input("Subject2: "))
        sub3 = int(input("Subject3: "))
        sub4 = int(input("Subject4: "))
        sub5 = int(input("Subject5: "))

        total = sub1 + sub2 + sub3 + sub4 + sub5
        percent = (total / 500) * 100

        print("Total :", total)
        print("Percentage :", percent)

    def triangleInfo():
        # Area part
        height = int(input("Height:"))
        breadth = int(input("Breadth:"))
        print("Area formula: (Height*Breadth)/2")
        area = (height * breadth) / 2
        print("Area of Triangle:", area)

        # Perimeter part
        height1 = int(input("Height1:"))
        height2 = int(input("Height2:"))
        breadth = int(input("Breadth:"))
        print("Perimeter formula: Height1+Height2+Breadth")
        perimeter = height1 + height2 + breadth
        print("Perimeter of Triangle:", perimeter)
    