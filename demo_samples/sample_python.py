# Sample Python code with various quality issues for demonstration

import os
import sys

def calculate_total(items):
    # This function has several issues
    total = 0
    for i in range(len(items)):
        total = total + items[i]
    return total

class UserManager:
    def __init__(self):
        self.users = {}
    
    def add_user(self, name, email):
        # Missing validation
        self.users[name] = email
    
    def get_user(self, name):
        # No error handling
        return self.users[name]
    
    def delete_user(self, name):
        # No existence check
        del self.users[name]

def process_data(data):
    # Poor variable naming and no error handling
    result = []
    for d in data:
        if d > 0:
            result.append(d * 2)
    return result

def main():
    # Poor structure and hardcoded values
    numbers = [1, 2, 3, 4, 5]
    total = calculate_total(numbers)
    print(f"Total: {total}")
    
    manager = UserManager()
    manager.add_user("John", "john@example.com")
    user = manager.get_user("John")
    print(f"User: {user}")
    
    data = [1, -2, 3, -4, 5]
    processed = process_data(data)
    print(f"Processed: {processed}")

if __name__ == "__main__":
    main()
