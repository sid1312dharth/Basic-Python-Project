while True:
    Name = input("Enter the Name: ")
    total = 0

    while True:
        Quantity = float(input("Enter the quantity: "))
        Amount = float(input("enter the amount: "))
        total += Amount * Quantity
        repeat = input("Add more items (yes/no): ")
        if repeat == "no" or repeat == "No":
            break

    print("-" * 40)
    print("Name of the costumer:", Name)
    print("Total: ", total)
    print("-" * 40)

    repeat1 = input("Add new customer (y/n): ")
    if repeat1 == "n" or repeat1 == "N":
        break