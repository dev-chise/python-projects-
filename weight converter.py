
option =input("choose beteween kg and lbs :")
weight= input("input your weight ):")
if option =="kg":
    print("your weight in kg is :"+ weight )
elif option=="lbs":
    lbs= int(weight)*2.20462
    print("your weight in lbs is :"+ str(round (lbs,1) ))
else:
    print("invalid input")

