import classes

print("Bridge Load Calculator")

# asks user to input a bridge material
print("Select bridge material type:")
print("1. Steel\n2. Concrete\n3. Wood")

# input validation, raise error if input isn't an int from 1-3
while True:
    try:
        material_type = int(input(""))
        if not (material_type >= 1 and material_type <= 3):
            raise ValueError
    except ValueError:
        print("Please enter a valid input (1-3)")
        continue
    break

# asks user to input a support type
print("Select support type:")
print("1. Simple support\n2. Fixed support\n3. Cantilever")

# input validation, same as above
while True:
    try:
        support_type = int(input(""))
        if not (support_type >= 1 and support_type <= 3):
            raise ValueError
    except ValueError:
        print("Please enter a valid input (1-3)")
        continue
    break

# asks user to input a beam length
print("Enter a beam length (m): ", end="")

# input validation, raise error if input not a float greater than 0
while True:
    try:
        beam_length = float(input(""))
        if not beam_length > 0:
            raise ValueError
    except ValueError:
        print("Enter a valid length value")
        continue
    break

# asks user to input a beam width
print("Enter a beam width (m): ", end="")

# input validation, raise error if input not a float greater than 0
while True:
    try:
        beam_width = float(input(""))
        if not beam_width > 0:
            raise ValueError
    except ValueError:
        print("Enter a valid width value")
        continue
    break

# asks user to input a beam height
print("Enter a beam height (m): ", end="")

# input validation, raise error if input not a float greater than 0
while True:
    try:
        beam_height = float(input(""))
        if not beam_height > 0:
            raise ValueError
    except ValueError:
        print("Enter a valid height value")
        continue
    break

# asks user to enter a uniform load on the bridge
print("Enter a uniform load (kg): ", end="")

# input validation, raise error if input not float > 0
while True:
    try:
        load = float(input(""))
        if not load > 0:
                raise ValueError
    except ValueError:
        print("Enter a valid load value")
        continue
    break

# create a bridge object with these user specified values
user_bridge = classes.Bridge(material_type, support_type, beam_length, beam_width, beam_height, load)

# formatted output
print(f"Stress: {user_bridge.calculate_stress()/1e6:.2f} MPa")
print(f"Deflection: {user_bridge.calculate_deflection()*1000:.2f} mm")
print(f"Safety factor: {user_bridge.calculate_safety_factor():.2f}")

# classify bridge by safety factor
if user_bridge.calculate_safety_factor() <= 1.0:
    print("\nYour bridge is very unsafe")
elif user_bridge.calculate_safety_factor() > 1.0 and user_bridge.calculate_safety_factor() < 1.75:
    print("\nYour bridge is moderately safe")
else:
    print("\nYour bridge is safe")


