from django.contrib import messages

def is_seller(user):
    if user.role == 'seller':
        messages.warning("You are not a seller")
    return user.role == 'seller'

def is_admin(user):
    return user.role == 'admin'

