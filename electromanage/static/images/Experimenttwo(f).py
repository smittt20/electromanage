# F.Write a menu-driven program to demonstrate the use of dictionary  in python:
# i)Create key/value pair dictionary.
# ii)Update/concatenate and delete item from existing dictionary.
# Find a key and print its value.

def main():
    my_dict = {}

    while True:
        print("\nMenu:")
        print("1. Create key/value pair in dictionary")
        print("2. Update dictionary")
        print("3. Concatenate dictionary")
        print("4. Delete item from dictionary")
        print("5. Find a key and print its value")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            dict_num = int(input("Enter the number of key/value pair to be created: "))
            for _ in range(dict_num):
                key = input("Enter the key: ")
                value = input("Enter the value: ")
                my_dict[key] = value
            print("Key/Value pair added successfully!")
        
        elif choice == '2':
            key = input("Enter the key to update: ")
            if key in my_dict:
                new_value = input("Enter the new value to update: ")
                my_dict[key] = new_value
                print("Updated value:", my_dict[key])
            else:
                print("Key not found in dictionary!")
        
        elif choice == '3':
            key = input("Enter the key for concatenation: ")
            if key in my_dict:
                new_value = input("Enter the new value for concatenation: ")
                my_dict[key] += new_value
                print("Updated value:", my_dict[key])
            else:
                print("Key not found in dictionary!")
        
        elif choice == '4':
            key = input("Enter the key to delete: ")
            if key in my_dict:
                del my_dict[key]
                print("Key/Value pair deleted successfully!")
            else:
                print("Key not found in dictionary!")
        
        elif choice == '5':
            key = input("Enter the key to find its value: ")
            if key in my_dict:
                print("Value for key '{}' is: {}".format(key, my_dict[key]))
            else:
                print("Key not found in dictionary!")
        
        elif choice == '6':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 to 6.")

if __name__ == "__main__":
    main()
