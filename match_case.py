day = "monday"

match day:
    case "monday":
        print("Start of the week")

    case "friday":
        print("Weekend is coming")

    case "sunday":
        print("Holiday")

    case _:
        print("Invalid day")



        # number example
        number = " 15"
        int_number = int(number)

        match int_number:
         case 15:
            print("The number is fifteen")
         case 20:
            print("The number is twenty")
         case 25:
            print("The number is out of range")   


        # list example

        data = ["shritej", 21]

        match data[1]:
            case 17:
              print("Not Eligible for voting ")
            case 21:
              print("Eligible for voting")
              


              # dic example

        form = {
    "username": "shritejl123",
    "password": "shritej@123"
}

match "email" in form.keys():
    case True:
        print("Email already provided")
    case False:
        print("Please enter your email")


       # set example
        permissions = {"read", "write"}

match True:
    case True if "admin" in permissions:
        print("Full access")

    case True if "write" in permissions:
        print("Write access")

    case True if "read" in permissions:
        print("Read-only access")



    # tuple example
employee = ("Rahul", "HR")

match employee[1]:
    case "HR":
        print("Human Resource Department")
    case "IT":
        print("Information Technology Department")
    case "Sales":
        print("Sales Department")
    case _:
        print("Department not found")

