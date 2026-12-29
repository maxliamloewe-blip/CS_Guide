# 02. Else in While Loops

start = str(input("Do you want to start the counter fir the rocket launch ( Yes or No ): ")
counter = 10

if start == "Yes":
   while counter > 1:
     print(counter)
     counter -= 1
   else:
       print("Launch!!!")
else:
    print("Launch will not be excuted")

# Else can be used in while loops without if conditions ( Line 6 - 13 ).

# Else excutes an action, when the loop is finished ( Line 10 & 11 ).
  
