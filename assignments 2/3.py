# Traffic Light Simulator

# This variable stores the color of the traffic light
light_color = "red"  # can be "red", "yellow", or "green"

# Check the color and decide what the driver should do
if light_color == "red":
    print("Stop")  # Red means stop

elif light_color == "yellow":
    print("Get ready to stop")  # Yellow means slow down and prepare

elif light_color == "green":
    print("Go")  # Green means you can drive

else:
    print("Invalid traffic light color")  # If input is not correct