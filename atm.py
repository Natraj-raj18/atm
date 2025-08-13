from datetime import datetime

pin = 2003
bal = 10000

date = datetime.now()
Date = date.strftime('%d/%m/%Y')
Time = date.strftime('%I:%M %p')

print(f'''
                       WELCOME TO SBI

        DATE: {Date}                   TIME: {Time} 

        BALANCE AMOUNT : {bal}
       ''')

print('Insert your ATM card :')
inserted = int(input('1 - Yes, 0 - No : '))
if inserted == 1:
    user_pin = int(input('Enter The PIN : '))
    if user_pin == pin:
        print('''
                Select The Language
                1. English
                2. Kannada
                3. Hindi
        ''')
        language = int(input('Select your language : '))

        print('''
                1. Deposit
                2. Withdrawal
                3. PIN Change
                4. Balance Check
        ''')
        option = int(input('Select your option : '))

        if option == 1:
            amount = int(input('Enter your amount : '))
            print('You are depositing :', amount)
            bal += amount
            print('Your new balance is :', bal)
            print('THANK YOU !!!')

        elif option == 2:
            amount = int(input('Enter your amount : '))
            if amount <= bal:
                print('You are withdrawing :', amount)
                bal -= amount
                print('Your new balance is :', bal)
            else:
                print('Insufficient balance!')
            print('THANK YOU !!!')

        elif option == 3:
            current_pin = int(input('Enter your current PIN : '))
            if current_pin == pin:
                new_pin = int(input('Enter new PIN : '))
                pin = new_pin
                print('PIN HAS BEEN CHANGED SUCCESSFULLY !!!')
                print('Your new PIN is :', pin)
            else:
                print('Incorrect current PIN!')

        elif option == 4:
            entered_pin = int(input('Enter your PIN : '))
            if entered_pin == pin:
                print('Your balance is :', bal)
            else:
                print('Incorrect PIN!')
            print('THANK YOU !!!')

        else:
            print("Invalid option selected!")

    else:
        print('Incorrect PIN!')
else:
    print("Card not inserted. Transaction cancelled.")
