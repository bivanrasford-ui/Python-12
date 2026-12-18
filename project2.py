import time
samaye = int(time.strftime('%H'))
print(samaye)
if(samaye<12):
    print("goodmorining sir")
elif(samaye <16 ):
    print("goodafternoon sir")
elif(samaye <19):
    print("good evening sir")
else:
    print("good night")
