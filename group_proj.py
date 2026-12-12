# CLASSROOM MATERIALS INVENTORY

materials = []

# CREATE
def create():
    print("\n--- ADD MATERIAL ---")

    id = input("Enter ID: ")
    name = input("Enter Material: ")
    quantity = input("Enter Quantity: ")

    materials.append({
        "id": id,
        "name": name,
        "quantity": quantity
    })

    print("Material added successfully!")


# READ
def read():
    print("\n--- MATERIAL LIST ---")

    for item in materials:
        print("ID:", item["id"])
        print("Material:", item["name"])
        print("Quantity:", item["quantity"])
        print("-------------------")

    if len(materials) == 0:
        print("No materials found.")


# UPDATE
def update():
    id = input("Enter ID to update: ")

    for item in materials:
        if item["id"] == id:
            item["name"] = input("New Material Name: ")
            item["quantity"] = input("New Quantity: ")
            print("Material updated!")
            return

    print("Material not found!")


# DELETE
def delete():
    id = input("Enter ID to delete: ")

    for item in materials:
        if item["id"] == id:
            materials.remove(item)
            print("Material deleted!")
            return

    print("Material not found!")


# MAIN PROGRAM
while True:
    print("\n===== CLASSROOM INVENTORY =====")
    print("1. Create Material")
    print("2. View Materials")
    print("3. Update Material")
    print("4. Delete Material")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        create()
    elif choice == "2":
        read()
    elif choice == "3":
        update()
    elif choice == "4":
        delete()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")