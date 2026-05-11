# Smart Security System

# These are boolean variables (they can be True or False)
has_keycard = True        # Does the person have a keycard?
knows_password = False    # Does the person know the password?
is_admin = False          # Is the person an admin?

# Check if the person is allowed access
# Rule: (has_keycard AND knows_password) OR is_admin
if (has_keycard and knows_password) or is_admin:
    print("Access granted")   # This runs if condition is True
else:
    print("Access denied")    # This runs if condition is False

