'''Custom Traffic Signal System
 Input signal color and time.
 Use conditions to determine:
o Action (Stop, Ready, Go)
o Handle malfunction scenarios (e.g., blinking yellow)'''

def traffic_system(signal_color, time):
    if signal_color == "Red":
        return "Stop"
    elif signal_color == "Yellow":
        if time < 5:
            return "Ready"
        else:
            return "Go"
    elif signal_color == "Green":
        return "Go"
    elif signal_color == "Blinking Yellow":
        return "Caution: Blinking Yellow - Proceed with Caution"
    else:
        return "Invalid Signal Color"
    
signal=input("Enter the traffic signal color(Red,Yellow,Green,Blinking Yellow):")
if signal=="Red":
    time=0
elif signal=="Yellow":
     time=int(input("Enter the time (in seconds):"))
elif signal=="Green":
    time=0
elif signal=="Blinking Yellow":
    time=0
else:
    time=0

print(traffic_system(signal, time))