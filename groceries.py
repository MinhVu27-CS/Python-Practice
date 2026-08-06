def add_item(groceries):
    # TODO: ask for item + quantity, add to dict
    item = input("Enter the item name: ")
    quantity = input("Enter the quantity: ")
    groceries[item] = int(quantity)

def view_items(groceries):
    # TODO: loop through and print each item
    for item in groceries:
        print(f"{item}: {groceries[item]}")

def delete_item(groceries):
    # TODO: ask which item to delete, use del
    item = input("Enter the item name to delete: ")
    if item in groceries:
        del groceries[item]
        print(f"{item} has been deleted.")

def load_groceries():
    groceries = {}
    try:
        with open("groceries.txt", "r") as file:
            for line in file:
                item, quantity = line.strip().split(", ")
                groceries[item] = int(quantity)
    except FileNotFoundError:
        pass 
    return groceries

def clear_groceries(groceries):
    groceries.clear()
    with open("groceries.txt", "w") as file:
        pass 
    print("All items have been cleared.")

def main():
    groceries = load_groceries()

    while True:
        action = input("Which action? (add/view/delete/clear/exit): ")
        if action == "add":
            add_item(groceries)
        elif action == "view":
            view_items(groceries)
        elif action == "delete":
            delete_item(groceries)
        elif action == "clear":
            clear_groceries(groceries)
        elif action == "exit":
            break
        else:
            print("Invalid action. Please try again.")

    with open("groceries.txt", "w") as file:  
        for item, quantity in groceries.items():
            file.write(f"{item}, {quantity}\n")
   
main()