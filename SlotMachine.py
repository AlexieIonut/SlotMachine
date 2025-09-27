import random

SYMBOLS = ['🍒', '🔔', '🍋', '⭐']
ponderi = [40, 35, 30, 20]
winning = 0
current_balance = 100


def bet_symbols():
    line = []
    for _ in range(3):
        element = random.choices(SYMBOLS, weights=ponderi, k=1)[0]
        line.append(element)
    return line

def check_winnings(line,bet):
    bet = int(bet)
    global current_balance
    if line[0] == line[1] == line[2]:
        if line[0] == '🍒':
            return 5 * bet
        elif line[0] == '🔔':
            return 7 * bet
        elif line [0] == '🍋':
            return 9 * bet
        elif line[0] == '⭐':
            return 11 * bet
    return 0

def printing_lines(line1,line2,line3):
    print(line1)
    print(line2)
    print(line3)

def try_again():
    user_input = input('Do you wanna continue ?')
    while user_input.lower() != 'y' and user_input.lower() != 'n':
        user_input = input('Do you wanna continue ?')


running = True
while running:
        print('Balance: ${}'.format(current_balance))
        bet = input('Enter your bet: ')
        try:
            if bet.isalpha():
                while True:
                    bet = input('Bet must be a number: ')
                    if bet.isdigit():
                        break
        except ValueError:
            print('Invalid Input !')
        if int(bet) > current_balance :
            print('Your current balance is lower than your bet, enter again !')
            continue
        line1 = bet_symbols()
        line2 = bet_symbols()
        line3 = bet_symbols()
        printing_lines(line1,line2,line3)
        total_winnings = check_winnings(line1,bet) + check_winnings(line2,bet) + check_winnings(line3,bet)
        current_balance -= int(bet)
        current_balance += total_winnings
        if current_balance <= 0:
            print('You lost all of your money !')
            print('Have a nice day !')
            break
        print('You won ${}'.format(total_winnings))
        print('Your balance is: ${}'.format(current_balance))
        user_input = input('Do you want to continue: (y/n)')
        if user_input.lower() == 'y':
            continue
        elif user_input.lower() == 'n':
            print('Have a nice day !')
            running = False
        else:
            try_again()
