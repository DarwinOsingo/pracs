
current_users = ['admin', 'jaden', 'maria', 'ethan', 'sophia']


new_users = ['ethan', 'olivia', 'sophia', 'liam', 'noah']
if new_users in current_users:
    print("sorry youll have to enter a new username")
else:
    for username in new_users:
        print(f"welcome {username}")
    