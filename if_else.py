num = 5

if num > 0:
    print("the number is positve ")

else:
    if num < 0:
     print("the number is negetive")
    else:
     print("the number is zero") 


     # string examople

     name = " admin"
      
     if name == "Admin":
            print("welcome as a admin")
     else:
        if name == "user":
            print(" welcome as a user")
        else:
            print("invalid input")


         # list example

        numbers = [10, 20 , 30 , 40]   

        if 40 in numbers:
            print(" 40 is in list")
        else:
            if 30 in numbers:
                print (" 30 is in numbers")
            else:
                print(" invalid input")


        # dic example
            student = {
                 "name" : "shritej",
               "marks" : 65,             
         }
            
            if student ["marks"] >= 80:
                print(" grade A")
            else:
                if student ["marks"] >= 60:
                    print(" grade b")
                else:
                    print("student is fail")  


        # set example

        colors = { "red" , "green" , "orange"}

        if "green" in colors:
            print(" green is present")
        elif " orange" in colors:
            print(" orange is present")
        else:
            print(" color not found")


        # tuple example

        employee = ( " shritej", " Analyst", 4)

        if employee[2] > 4:
            print("seniour employee")
        elif employee[2] >= 4: 
            print(" junior employee")
        else:
            print ("intern")

