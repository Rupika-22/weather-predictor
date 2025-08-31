import requests
import json
api="4f6315e13bc268693d602c5788aa5723"
city=input("enter the city name:")
url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api}"
r=requests.get(url)
j=r.json()
re=json.dumps(j,indent=2)
opt="yes"
while opt=="yes":
    print(j)
    print("1.Coord ")
    print("2.weather")
    print("3.base")
    print("4.visibility")
    print("5.wind")
    print("6.clouds")
    print("7.Dt")
    print("8.Sys")
    print("9.timezone")
    print("10.id")
    print("11.name")
    print("12.cod")
    i=input("enter the report u want:")
    if(i=="1"):
        print("1.longitude")
        print("2.lattitude")
        print("3.both")
        
        e=input("enter your choice:")
        if(e=="1"):
            print(j["coord"]["lon"])
        elif(e=="2"):    
            print(j["coord"]["lat"])
        else:
            print(j["coord"])
    elif(i=="2"):
        print("1.id")
        print("2.main")
        print("3.description")
        print("4.icon")
        print("5. need the all the data")
        e1=input("choose one of the option:")
        if(e1=="1"):
            print(j["weather"][0]["id"])
        elif(e1=="2"):
            print(j["weather"][0]["main"])
        elif(e1=="3"):
            print(j["weather"][0]["description"])
        elif(e1=="4"):
            print(j["weather"][0]["icon"])
        else:
            print(j["weather"][0])
    elif(i=="3"):
        e2=input("you want base or main")
        if e2=="base":
            print(j["base"])
        else:
            print(j["main"])
    elif(i=="4"):
        print(j["visibility"])
    elif(i=="5"):
        print(j["wind"])
    elif(i=="6"):
        print(j["clouds"])
    elif(i=="7"):
        print(j["dt"])
    elif(i=="8"):
        print("1.country")
        print("2.sunrise")
        print("3.sunset")
        e3=input("enter your choice:")
        if(e3=="1"):
            print(j["sys"]["country"])
        elif(e3=="2"):
            print(j["sys"]["sunrise"])
        elif(e3=="3"):
            print(j["sys"]["sunset"])
    elif(i=="9"):
        print(j["timezone"])
    elif(i=="10"):
        print(j["id"])
    elif(i=="11"):
        print(j["name"])
    elif(i=="12"):
        print(j["cod"])
    
    