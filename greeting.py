import time
def greet(name):
    current_hour = time.localtime().tm_hour

    if 5 <= current_hour < 12:
        greeting = "Good Morning"
    elif 12 <= current_hour < 17:
        greeting = "Good Afternoon"
    elif 17 <= current_hour < 21:
        greeting = "Good Evening"
    else:
        greeting = "Good Night"

    return f"{greeting}, {name}!"
if __name__ == "__main__":
    user_name = input("Enter your name: ")
    print(greet(user_name))

# Example usage:
# print(greet("Alice"))