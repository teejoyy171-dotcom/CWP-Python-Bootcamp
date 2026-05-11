# Weather Decision Maker

# These are boolean values (True or False)
is_sunny = False
is_windy = True
is_raining = True

# Decide what the person should do based on weather conditions

if is_sunny and not is_windy:
    print("Go outside")  # Nice weather

elif is_raining and is_windy:
    print("Stay home")  # Bad weather

elif is_raining:
    print("Carry an umbrella")  # Rain but not too bad

elif is_sunny:
    print("Go outside and enjoy the sun")  # Sunny weather

else:
    print("Weather is unclear, be careful")  # Default case