expenses = []


def add_expense():
    name = input("Nom de la depense : ")
    amount = float(input("Montant : "))
    expenses.append((name, amount))
    print("Dépense ajoutée")


def show_expenses():
    if len(expenses) == 0:
        print("0 dépense")
    elif len(expenses) == 1:
        print("1 dépense")
    else:
        print(len(expenses), "dépenses")

    for i in range(len(expenses)):
        name, amount = expenses[i]
        print(f"{i + 1}. {name} : {amount:.2f}")


def show_total():
    total = 0
    for name, amount in expenses:
        total += amount
    print(f"{total:.2f}")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            show_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()