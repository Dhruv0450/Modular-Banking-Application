
def get_amount():

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return None

        return amount

    except ValueError:
        print("Invalid input. Enter a numeric amount.")
        return None


def display_welcome():

    print("=" * 40)
    print("       PYTHON MODULAR BANK")
    print("=" * 40)
