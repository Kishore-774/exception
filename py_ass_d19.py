class BankError(Exception):
    pass

amount = int(input("Enter your withdraw amount"))

try:
    if amount >=2000:
        print("collect your amount", amount)
    else:
        raise(BankError("Oops, because we need minimam balance", 2000))
except BankError as bank:
    print(bank)
print("thank you for your visiting")  