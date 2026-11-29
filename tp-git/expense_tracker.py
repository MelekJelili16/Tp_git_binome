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


def delete_expense():
    if len(expenses) == 0:
        print("Aucune depense a supprimer.")
        return

    num = int(input("Numero de la depense a supprimer : "))
    if 1 <= num <= len(expenses):
        removed_name, removed_amount = expenses.pop(num - 1)
        print(f"{removed_name} supprimé")
    else:
        print("Numero invalide.")


def show_average():
    if len(expenses) == 0:
        print("0.00")
        return

    total = 0
    for name, amount in expenses:
        total += amount
    avg = total / len(expenses)
    print(f"{avg:.2f}")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add an expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        print("5. Delete an expense")
        print("6. Show average")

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
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            show_average()
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()