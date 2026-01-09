signal_color = input("red / yellow / green : ")

match signal_color:
    case "red":
        print("Stop")
    case "yellow":
        print("Slow Down")
    case "green":
        print("Go")
    case _:
        print(f"Unknown Color'{signal_color}'")            