# Online Shopping Checker

# Boolean values
has_items_in_cart = True
payment_successful = False

# Check if user can checkout
if has_items_in_cart and payment_successful:
    print("Checkout successful")  # Everything is okay

else:
    # Explain why checkout failed using proper structure

    if not has_items_in_cart and not payment_successful:
        print("Checkout failed: No items in cart and payment was not successful")

    elif not has_items_in_cart:
        print("Checkout failed: Your cart is empty")

    elif not payment_successful:
        print("Checkout failed: Payment was not successful")