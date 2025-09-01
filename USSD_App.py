# C:\Users\Hp Envy Pro-4\Documents\0 SQI OCTOBER COHORT\CLASS RESOURCES\8. Python\Assignment


'''
Mr Damilare
python USSD_App.py

Phone Number: 1234567890
Pin: 1234
USSD: *312#
'''







# work on this later
import time
import json
import os

class Network:
    def __init__(self, name):
        self.name = name
        self.users = {}
        self.data_plans = {}
        self.business_plans = {}
        self.xtra_value_plans = {}
        self.roaming_plans = {}
        self.load_default_plans()
        self.load_users()
        
    def load_default_plans(self):
        # Data Plans
        self.data_plans = {
            'daily': [
                {'name': '100Mb', 'price': 100, 'validity': '1 Day'},
                {'name': '1Gb', 'price': 300, 'validity': '1 Day'},
                {'name': '3.2Gb', 'price': 1000, 'validity': '1 Day'}
            ],
            'weekly': [
                {'name': '3.5Gb', 'price': 1500, 'validity': '7 Days'},
                {'name': '8.5Gb', 'price': 3000, 'validity': '7 Days'},
                {'name': '20Gb', 'price': 5000, 'validity': '7 Days'}
            ],
            'monthly': [
                {'name': '1.5Gb', 'price': 1500, 'validity': '30 Days'},
                {'name': '5Gb', 'price': 3000, 'validity': '30 Days'},
                {'name': '15Gb', 'price': 7000, 'validity': '30 Days'}
            ],
            'special': [
                {'name': '4.5GB', 'price': 1000, 'validity': '1 Day'},
                {'name': '7GB', 'price': 1500, 'validity': '1 Day'}
            ]
        }
        
        # Business Plans
        self.business_plans = {
            'bizPlus': [
                {'name': '1.4GMb', 'price': 600, 'validity': '3 Days'},
                {'name': '2.1Gb', 'price': 900, 'validity': '7 Days'}
            ],
            'broadband': [
                {'name': '30Gb', 'price': 9000, 'validity': '30 Days'},
                {'name': 'Silver - Monthly FUP', 'price': 30000, 'validity': '30 Days'},
                {'name': 'Ruby - Monthly FUP', 'price': 45000, 'validity': '30 Days'}
            ],
            'enterprise': [
                {'name': '500Gb (Basic)', 'price': 58000, 'validity': '30 Days'},
                {'name': '500Gb (Advanced)', 'price': 61000, 'validity': '30 Days'},
                {'name': '300Gb (Advanced)', 'price': 54000, 'validity': '30 Days'}
            ]
        }
        
        # XtraValue Plans
        self.xtra_value_plans = {
            'xtraData': [
                {'name': '7days 600MB +2mins +2 SMS', 'price': 500},
                {'name': '30days 6GB +17mins +5 SMS', 'price': 1500},
                {'name': 'N8,500 & 1GB for 30days', 'price': 2000}
            ],
            'xtraTalk': [
                {'name': '30days 300MB', 'price': 5000},
                {'name': '30days 650MB', 'price': 10000},
                {'name': 'N17,500 & 1GB for 30days', 'price': 3500}
            ],
            'valueData': [
                {'name': '6.75GB', 'price': 3000, 'validity': '30 Days'},
                {'name': '14.5GB', 'price': 5000, 'validity': '30 Days'}
            ]
        }
        
        # Roaming Plans
        self.roaming_plans = {
            'travelPass': [
                {'name': '1day(Voice+Data) 10mins/20SMS +250MB', 'price': 5000},
                {'name': '7days(Voice) 50mins/100SMS +250MB', 'price': 10000},
                {'name': '30days 5GB Data', 'price': 40000}
            ]
        }
    
    def load_users(self):
        filename = f"{self.name}_users.json"
        if os.path.exists(filename):
            try:
                with open(filename, 'r') as f:
                    self.users = json.load(f)
            except:
                # Create default user if file is corrupted
                self.users = {
                    "1234567890": {
                        "pin": "1234",
                        "balance": 5000000.00,
                        "airtime": 1000.00,
                        "data": 1000.00,
                        "transactions": []
                    }
                }
        else:
            # Create default user for new network
            self.users = {
                "1234567890": {
                    "pin": "1234",
                    "balance": 5000000.00,
                    "airtime": 1000.00,
                    "data": 1000.00,
                    "transactions": []
                }
            }
    
    def save_users(self):
        filename = f"{self.name}_users.json"
        with open(filename, 'w') as f:
            json.dump(self.users, f, indent=2)
    
    def register_user(self):
        print(f"\n{'='*45}")
        print(f"{f' {self.name} User Registration ':=^45}")
        print(f"{'='*45}")
        
        while True:
            phone = input("\nEnter phone number: ").strip()
            if phone in self.users:
                print("Phone number already registered!")
                continue
                
            if len(phone) != 10 or not phone.isdigit():
                print("Invalid phone number! Must be 10 digits")
                continue
                
            break
        
        pin = input("Create 4-digit PIN: ").strip()
        while len(pin) != 4 or not pin.isdigit():
            print("PIN must be 4 digits")
            pin = input("Create 4-digit PIN: ").strip()
        
        self.users[phone] = {
            "pin": pin,
            "balance": 0.0,
            "airtime": 0.0,
            "data": 0.0,
            "transactions": []
        }
        
        print("\nRegistration successful!")
        print(f"New balance: ₦0.00")
        return phone
    
    def authenticate(self, phone):
        if phone not in self.users:
            return False
            
        attempts = 3
        while attempts > 0:
            pin = input("Enter your PIN: ").strip()
            if pin == self.users[phone]['pin']:
                return True
                
            attempts -= 1
            print(f"Invalid PIN! {attempts} attempts remaining")
            
        return False
    
    def run_ussd(self):
        print(f"\nWelcome to {self.name} USSD Banking")
        print("Dial *312# to continue")
        
        # USSD input loop
        while True:
            ussd = input("\nUSSD: ").strip()
            if ussd == '*312#':
                break
            user = input('Invalid USSD code!\n\nPress enter to try again or 1 to exit: ')
            if user == '1':
                print('Thank you for using our service!')
                return
        
        # Phone number input
        while True:
            phone = input("\nEnter your phone number: ").strip()
            if phone in self.users:
                break
                
            print("\nPhone number not registered!")
            choice = input("1. Register\n2. Try again\n3. Exit\n\nChoice: ")
            if choice == '1':
                phone = self.register_user()
                break
            elif choice == '3':
                print('Thank you for using our service!')
                return
        
        # Authentication
        if not self.authenticate(phone):
            print("\nToo many failed attempts. Try again later.")
            print('Thank you for using our service!')
            return
            
        print("\nAuthentication successful!")
        self.dashboard(phone)
        self.save_users()
    
    def dashboard(self, phone):
        while True:
            print(f"\n{'='*45}")
            print(f"{f' {self.name} Dashboard ':=^45}")
            print(f"{'='*45}")
            
            print("""
    1. Data Plans
    2. Business Plans
    3. XtraValue Plans
    4. Roaming/Int'l Plans
    5. Airtime & Data Balance
    6. Buy/Send Airtime & Data
    7. View Transactions
    0. Logout
    #. Exit
            """)
            
            choice = input("Choice: ").strip()
            
            if choice == '1':
                self.data_plans_menu(phone)
            elif choice == '2':
                self.business_plans_menu(phone)
            elif choice == '3':
                self.xtra_value_menu(phone)
            elif choice == '4':
                self.roaming_menu(phone)
            elif choice == '5':
                self.check_balance(phone)
            elif choice == '6':
                self.buy_send_menu(phone)
            elif choice == '7':
                self.view_transactions(phone)
            elif choice == '0':
                print(f"\nLogged out of {self.name}")
                return
            elif choice == '#':
                print(f"\nThank you for using {self.name}!")
                exit()
            else:
                print("Invalid choice!")
    
    # All other menu methods follow the same pattern as below
    # For brevity, I'll show a couple of examples
    
    def data_plans_menu(self, phone):
        while True:
            print(f"\n{'='*45}")
            print(f"{f' {self.name} Data Plans ':=^45}")
            print(f"{'='*45}")
            
            print("""
    1. Daily Plans
    2. Weekly Plans
    3. Monthly Plans
    4. Special Offers
    0. Back
    #. Exit
            """)
            
            choice = input("Choice: ").strip()
            
            if choice == '1':
                self.show_plans(phone, self.data_plans['daily'], "Daily Plans")
            elif choice == '2':
                self.show_plans(phone, self.data_plans['weekly'], "Weekly Plans")
            elif choice == '3':
                self.show_plans(phone, self.data_plans['monthly'], "Monthly Plans")
            elif choice == '4':
                self.show_plans(phone, self.data_plans['special'], "Special Offers")
            elif choice == '0':
                return
            elif choice == '#':
                print(f"\nThank you for using {self.name}!")
                exit()
            else:
                print("Invalid choice!")
    
    def show_plans(self, phone, plans, plan_type):
        print(f"\n{'='*45}")
        print(f"{f' {self.name} {plan_type} ':=^45}")
        print(f"{'='*45}")
        
        for i, plan in enumerate(plans, 1):
            print(f"{i}. {plan['name']} - ₦{plan['price']} - {plan.get('validity', '')}")
        
        print("\n0. Back")
        print("#. Exit")
        
        while True:
            choice = input("\nChoose plan: ").strip()
            
            if choice == '0':
                return
            if choice == '#':
                print(f"\nThank you for using {self.name}!")
                exit()
            
            try:
                plan_idx = int(choice) - 1
                if 0 <= plan_idx < len(plans):
                    plan = plans[plan_idx]
                    if self.process_purchase(phone, plan['price']):
                        print(f"\nSuccess! You've purchased {plan['name']} for ₦{plan['price']}")
                        validity = plan.get('validity', '')
                        if validity:
                            print(f"Validity: {validity}")
                    return
            except ValueError:
                pass
                
            print("Invalid choice!")
    
    def process_purchase(self, phone, amount):
        user = self.users[phone]
        if user['balance'] < amount:
            print("\nInsufficient funds!")
            return False
            
        confirm = input(f"\nConfirm purchase of ₦{amount}? (Y/N): ").strip().upper()
        if confirm == 'Y':
            user['balance'] -= amount
            user['transactions'].append({
                "type": "Plan Purchase",
                "amount": amount,
                "date": time.strftime("%Y-%m-%d %H:%M:%S")
            })
            return True
        return False
    
    # All other methods (business_plans_menu, xtra_value_menu, etc.) 
    # would follow similar patterns to data_plans_menu
    
    def check_balance(self, phone):
        user = self.users[phone]
        print(f"\n{'='*45}")
        print(f"{f' {self.name} Account Balance ':=^45}")
        print(f"{'='*45}")
        
        print(f"\nAccount Balance: ₦{user['balance']:.2f}")
        print(f"Airtime Balance: ₦{user['airtime']:.2f}")
        print(f"Data Balance: {user['data']:.2f} MB")
        
        input("\nPress Enter to continue...")
    
    def buy_send_menu(self, phone):
        # Implementation similar to your original buy_send_air_data
        # but using self.users instead of global users
        pass
    
    def view_transactions(self, phone):
        # Implementation similar to your original view_transaction
        # but using self.users instead of global users
        pass

class USSDApp:
    def __init__(self):
        self.networks = {}
        self.load_networks()
    
    def load_networks(self):
        if os.path.exists("networks.json"):
            try:
                with open("networks.json", "r") as f:
                    network_names = json.load(f)
                    for name in network_names:
                        self.networks[name] = Network(name)
            except:
                # Create default network if file is corrupted
                self.networks["SQI"] = Network("SQI")
        else:
            # Create default network
            self.networks["SQI"] = Network("SQI")
    
    def save_networks(self):
        with open("networks.json", "w") as f:
            json.dump(list(self.networks.keys()), f)
    
    def main_menu(self):
        while True:
            print("\n" + "=" * 50)
            print("USSD Banking Platform".center(50))
            print("=" * 50)
            print("""
    1. Use Existing Network
    2. Register New Network
    3. Exit
            """)
            
            choice = input("Choice: ").strip()
            
            if choice == '1':
                self.select_network()
            elif choice == '2':
                self.register_network()
            elif choice == '3':
                print("\nThank you for using our service!")
                exit()
            else:
                print("Invalid choice!")
    
    def select_network(self):
        if not self.networks:
            print("\nNo networks available. Please register a network first.")
            return
            
        print("\nAvailable Networks:")
        networks = list(self.networks.keys())
        for i, name in enumerate(networks, 1):
            print(f"{i}. {name}")
        
        print("\n0. Back")
        
        while True:
            try:
                choice = int(input("\nSelect network: "))
                if choice == 0:
                    return
                network_name = networks[choice - 1]
                self.networks[network_name].run_ussd()
                return
            except (ValueError, IndexError):
                print("Invalid selection. Please try again.")
    
    def register_network(self):
        print("\n" + "=" * 50)
        print("Register New Network".center(50))
        print("=" * 50)
        
        name = input("\nEnter network name: ").strip()
        if name in self.networks:
            print(f"\nNetwork '{name}' already exists!")
            return
            
        # Simple "admin" password for demonstration
        password = input("Set admin password: ").strip()
        confirm = input("Confirm password: ").strip()
        
        if password != confirm:
            print("\nPasswords do not match!")
            return
            
        self.networks[name] = Network(name)
        self.save_networks()
        print(f"\nNetwork '{name}' registered successfully!")

if __name__ == "__main__":
    app = USSDApp()
    app.main_menu()























# FINAL ATTEMPT - Gaveup on Modularization for now... will comeback to it on a later date. Too much assignment

users = {
    "1234567890": {
        "pin": "1234",
        "balance": 5000000.00,
        "airtime": 1000.00,
        "data": 1000.00, 
        "transactions": []
    }
}

def ussd_app():
    print("\nWelcome to SQI Mobile Banking USSD App")
    print("Dial *312# to continue")
    
    # Simulate USSD dialing
    ussd = input("\nUSSD: ").strip()

    while ussd != '*312#':
        user = input('Invalid ussd code!. \n\nPress enter to Try again or 1 to exit: ')
        if user == '1':
            print('Thank you for using our service!')
            exit()

        ussd = input('\nUSSD: ')    #kinda loopy
    
    phone = input("\nEnter your phone number: ").strip()
    
    if phone not in users:
        user= input('Phone number not registered!. \n\nPress enter to Try again or 1 to exit: ')
        if user == '1':
            print('Thank you for using our service!')
            exit()
        
        phone = input("\nEnter your phone number: ").strip() #kinda loopy
    
    
    pin = input("Enter your 4-digit PIN: ").strip()
    
    # PIN verification
    attempts = 3
    while attempts > 0:
        if pin != users[phone]['pin']:
            attempts -= 1
            print(f"\nIncorrect PIN! {attempts} attempts remaining")

            pin = input("Enter your 4-digit PIN: ").strip() #kinda loopy
        
        else:
            print("\nAuthentication successful!")
            dashboard(phone)            
    
    print("\nToo many failed attempts. Try again later.")
    print('Thank you for using our service!')
    exit()            

    dashboard(phone)


def dashboard(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Dashboard  ':=^45}")
    print(f"{'='*45}")
    
    print("""
    1. Data plan
    2. Enjoy 4.5GB for N1000
    3. Enjoy 7GB for N1500
    4. Business Plans
    5. XtraValue
    6. Roaming/Int'l
    7. Airtime & Data Balance
    8. Buy/Send Airtime & Data
    9. View Transactions
    #. Exit
    """)

    user = input('Choice: ').strip()
    if user == '1':
        dataplan(phone)
    elif user == '2':
        plan45Gb(phone)
    elif user == '3':
        plan7Gb(phone)
    elif user == '4':
        bizplan(phone)
    elif user == '5':
        xtraval(phone)
    elif user == '6':
        roaming(phone)
    elif user == '7':
        air_data_bal(phone) 
    elif user == '8':
        buy_send_air_data(phone)    
    elif user == '9':
        view_transaction(phone) 
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        dashboard(phone)     #recursive function


def dataplan(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Data Plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. Daily plan
    2. Weekly plan
    3. Monthly plan
    0. Go to menu
    #. Exit
    """)

    user = input('Choice: ').strip()
    if user == '1':
        dailyplan(phone)
    elif user == '2':
        weeklyplan(phone)
    elif user == '3':
        monthlyplan(phone)
    elif user == '0':
        dashboard(phone)
    else:
        print(f"\nThank you {phone} for using our service!")
        exit()


def dailyplan(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Daily plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. 100Mb for ₦100
    2. 1Gb for ₦300
    3. 3.2Gb for ₦1000
    0. Go to menu
    #. Exit
    """)
            
    user = input('Choice: ').strip()

    if user in ['1', '2', '3']:
        plans = {
    '1': ('100Mb', '₦100', '1 Day'),
    '2': ('1Gb', '₦300', '1 Day'),                
    '3': ('3.2Gb', '₦1000', '1 Day')
    }
        data, cost, duration = plans[user]
        print(f'\nYou have successfully purchased {data} for {cost}. Duration: {duration}')
        dailyplan(phone)

    elif user == '0':
        dashboard(phone)       

    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()        

    else:
        print('Invalid input\n')
        dailyplan(phone) 

def weeklyplan(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Weekly plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. 3.5Gb for ₦1500
    2. 8.5Gb for ₦3000
    3. 20Gb for ₦5000
    0. Go to menu
    #. Exit
    """)

    user = input('Choice: ').strip()

    if user in ['1', '2', '3']:
        plans = {
    '1': ('3.5Gb', '₦1,500', '7 Days'),
    '2': ('8.5Gb', '₦3,000', '7 Days'),                
    '3': ('20Gb', '₦5,000', '7 Days')
    }
        data, cost, duration = plans[user]
        print(f'\nYou have successfully purchased {data} for {cost}. Duration: {duration}')
        weeklyplan(phone)

    elif user == '0':
        dashboard(phone)       

    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()        
            
    else:
        print('Invalid input\n')
        weeklyplan(phone) 

def monthlyplan(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Monthly plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. 1.5Gb for N1500
    2. 5Gb for N3000
    3. 15Gb for N7000
    0. Go to menu
    #. Exit
    """)

    user = input('Choice: ').strip()

    if user in ['1', '2', '3']:
        plans = {
    '1': ('1.5Gb', '₦1,500', '30 Days'),
    '2': ('5Gb', '₦3,000', '30 Days'),                
    '3': ('15Gb', '₦7,000', '30 Days')
    }
        data, cost, duration = plans[user]
        print(f'\nYou have successfully purchased {data} for {cost}. Duration: {duration}')
        monthlyplan(phone)

    elif user == '0':
        dashboard(phone)       

    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()        
            
    else:
        print('Invalid input\n')
        monthlyplan(phone)     


def plan45Gb(phone):
    print('You have successfully purchased 4.5Gb for N1000. Duration of 1 Day')
    dashboard(phone)


def plan7Gb(phone):
    print('You have successfully purchased 7Gb for N1500. Duration of 1 Day')
    dashboard(phone)


def bizplan(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Business Plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. BizPlus Bundles & VAS
    2. Broadband Bundles
    3. Enterprise Wifi Bundles
    4. Data Coupon
    0. Go to menu
    #. Exit
    """)
    
    user = input('Choice: ').strip()
    if user == '1':
        bizPlus(phone)
    elif user == '2':
        broadband(phone)
    elif user == '3':
        enterprise(phone)
    elif user == '4':
        coupon(phone)
    elif user == '0':
        dashboard(phone)     
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        bizplan(phone)    

def bizPlus(phone):
        print(f"\n\n{'='*45}")
        print(f"{'  BizPlus Bundles & VAS  ':=^45}")
        print(f"{'='*45}")

        print("""
    1. Special Data Bundles
    2. Update BizPlus VAS Elements
    0. Go to menu
    #. Exit
    """)
            
        user = input('Choice: ').strip()
        if user == '1':
            print('You have successfully purchased 1.4GMb for N600. Duration of 3 Day')  
            dashboard(phone)
        elif user == '2':
            print('You have successfully purchased 2.1Gb for N900. Duration of 7 Day')
            dashboard(phone)    
        elif user == '0':
            dashboard(phone)                  
        elif user == '#':
            print(f"\nThank you {phone} for using our service!")
            exit()
        else:
            print('Invalid input\n')
            bizPlus(phone)    

def broadband(phone):
        print(f"\n\n{'='*45}")
        print(f"{'  Broadband Bundles  ':=^45}")
        print(f"{'='*45}")

        print("""
    1. Capped Plans
    2. Unlimited Plans
    3. Broadband Points Balance
    0. Go to menu
    #. Exit
    """)

        user = input('Choice: ').strip()
        if user == '1':
            print('You have successfully purchased 30Gb for N9000. Duration of 30 Days')  
            dashboard(phone)
        elif user == '2':
            print('You have successfully purchased Silver - Monthly FUP N30000. Duration of 30 Days')
            dashboard(phone)
        elif user == '3':
            print('You have successfully purchased Ruby - Monthly FUP N45000. Duration of 30 Days')
            dashboard(phone)
        elif user == '0':
            dashboard(phone)                  
        elif user == '#':
            print(f"\nThank you {phone} for using our service!")
            exit()
        else:
            print('Invalid input\n')
            broadband(phone)    

def enterprise(phone):
        print(f"\n\n{'='*45}")
        print(f"{'  Enterprise Wifi Bundles  ':=^45}")
        print(f"{'='*45}")

        print("""
    1. Basic Plan (Indoor)
    2. Advanced Plan (Indoor_512 users)
    3. Advanced Plan (Indoor_256 users)
    0. Go to menu
    #. Exit
    """)

        user = input('Choice: ').strip()
        if user == '1':
            print('You have successfully purchased 500Gb for N58000. Duration of 30 Days')  
            dashboard(phone)
        elif user == '2':
            print('You have successfully purchased 500Gb for N61000. Duration of 30 Days')
            dashboard(phone)
        elif user == '3':
            print('You have successfully purchased 300Gb for N54000. Duration of 30 Days')
            dashboard(phone)
        elif user == '0':
            dashboard(phone)                  
        elif user == '#':
            print(f"\nThank you {phone} for using our service!")
            exit()
        else:
            print('Invalid input\n')
            enterprise(phone)  

def coupon(phone):
        print(f"\n\n{'='*45}")
        print(f"{'   Coupons  ':=^45}")
        print(f"{'='*45}")

        print("""
    1. Redeem Data Coupon
    2. Data Coupon Status
    0. Go to menu
    #. Exit
    """)

        user = input('Choice: ').strip()
        if user == '1':
            coupon = int(input('Enter Coupon Code: '))
            print(f'You have {coupon}% discount on purchase')  
            dashboard(phone)
        elif user == '2':
            coupon = int(input('Enter Coupon Code: '))
            if coupon < 0:
                print(f'Your {coupon}% discount coupon is inactive')
                coupon(phone)
            
            if coupon <= 100:
                print(f'Your {coupon}% discount coupon is active')
                coupon(phone)
                
            else:
                print('Invalid coupon\n')
                coupon(phone)
        elif user == '0':
            dashboard(phone)                  
        elif user == '#':
            print(f"\nThank you {phone} for using our service!")
            exit()
        else:
            print('Invalid input\n')
            coupon(phone)


def xtraval(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  XtraValue Plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. XtraData
    2. XtraTalk
    3. Value Data
    0. Go to menu
    #. Exit
    """)

    user = input('Choice: ').strip()
    if user == '1':
        xtraData(phone)
    elif user == '2':
        xtraTalk(phone)
    elif user == '3':
        valdata(phone)
    elif user == '0':
        dashboard(phone)     
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        xtraval(phone) 

def xtraData(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  XtraData plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. XtraData 500
    2. XtraData 1500
    3. XtraData 3000
    0. Go to menu
    #. Exit
    """) 
    
    user = input('Choice: ').strip()
    if user == '1':
        xtraData500(phone)
    elif user == '2':
        xtraData1500(phone)
    elif user == '3':
        xtraData3000(phone)
    elif user == '0':
        dashboard(phone)     
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        xtraData(phone)

def xtraData500(phone):
    print('You have successfully purchased 7days 600MB +2mins +2 SMS') 
    dashboard(phone) 

def xtraData1500(phone):
    print('You have successfully purchased 30days 6GB +17mins +5 SMS') 
    dashboard(phone) 

def xtraData3000(phone):
    print('You have successfully received N8,500 & 1GB for 30days @N2,000')
    dashboard(phone) 


def xtraTalk(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  XtraTalk Plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. XtraTalk 500
    2. XtraTalk 1500
    3. XtraTalk 3000
    0. Go to menu
    #. Exit
    """)
    
    user = input('Choice: ').strip()
    if user == '1':
        xtraTalk500(phone)
    elif user == '2':
        xtraTalk1500(phone)
    elif user == '3':
        xtraTalk3000(phone)
    elif user == '0':
        dashboard(phone)     
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        xtraTalk(phone) 

def xtraTalk500(phone):
    print('You have successfully purchased 30days 300MB @N5,000')  
    dashboard(phone) 

def xtraTalk1500(phone):
    print('You have successfully purchased 30days 650MB @N10,000') 
    dashboard(phone) 

def xtraTalk3000(phone):
    print('You have successfully received N17,500 & 1GB for 30days @N3,500')
    dashboard(phone) 


def valdata(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Value Data Plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. 6.75GB at N3,000
    2. 14.5GB at N5,000
    0. Go to menu
    #. Exit
    """)
    
    user = input('Choice: ').strip()
    if user == '1':
        print('You have successfully purchased 6.75GB at N3,000 for 30days')
        dashboard(phone)  
    elif user == '2':
        print('You have successfully purchased 14.5GB at N5,000 for 30days') 
        dashboard(phone)
    elif user == '0':
        dashboard(phone)     
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        valdata(phone) 


def roaming(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Roaming/Intg\'l Plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. TravelPass plan
    2. Data Hybrid
    3. Premium Data Roaming
    0. Go to menu
    #. Exit
    """)
    
    user = input('Choice: ').strip()
    if user == '1':
        travelPass(phone)
    elif user == '2':
        datahybrid(phone)
    elif user == '3':
        premiumdata(phone)
    elif user == '0':
        dashboard(phone)     
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        roaming(phone) 

def travelPass(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  TravelPass plan  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. Daily
    2. Weekly
    3. Monthly
    0. Go to menu
    #. Exit
    """)
            
    user = input('Choice: ').strip()
    if user == '1':
        print('You have successfully purchased 1day(Voice+Data) 10mins/20SMS +250MB @N5,000')  
        dashboard(phone) 
    elif user == '2':
        print('You have successfully purchased 7days(Voice) 50mins/100SMS +250MB @N10,000')
        dashboard(phone) 
    elif user == '3':
        print('You have successfully purchased 30days 5GB Data @N40,000')
        dashboard(phone) 
    elif user == '0':
        dashboard(phone)                  
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        travelPass(phone)     #recursive function  

def datahybrid(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Data Hybrid  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. Eligible Bundle 
    2. Eligible Destinations
    0. Go to menu
    #. Exit
    """)

    user = input('Choice: ').strip()
    if user == '1':
        print('You have successfully purchased 7Gb for N3500. Duration of 1 Days')  
        dashboard(phone)
    elif user == '2':
        print('1. UAE(DU, Etisalat)')
        choice = input('\nEnter choice: ')
        if choice == '1':
            print('You have successfully purchased 7Gb for N3500. Duration of 1 Days for Etisalat, DU.')
            dashboard(phone)
    elif user == '0':
        dashboard(phone)                  
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        datahybrid(phone)    

def premiumdata(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Premium Data Roaming  ':=^45}")
    print(f"{'='*45}")

    print("""
    1. Activate
    2. Deactivate
    0. Go to menu
    #. Exit
    """)

    user = input('Choice: ').strip()
    if user == '1':
        print('Your Premium Data Roaming Data Plan as been activated') 
        dashboard(phone)  
    elif user == '2':
        print('Your Premium Data Roaming Data Plan as been deactivated') 
        dashboard(phone) 
    elif user == '0':
        dashboard(phone)                  
    elif user == '#':
        print(f"\nThank you {phone} for using our service!")
        exit()
    else:
        print('Invalid input\n')
        premiumdata(phone)  


def air_data_bal(phone): 
    print(f"\n\n{'='*45}")
    print(f"{'  Check Balance  ':=^45}")
    print(f"{'='*45}")

    user = users[phone]

    print(f"\nSmartTALK Main Bal: ₦{user['balance']:.2f} remaining.")
    print(f"TALKtime Bal: ₦{user['balance']:.2f} remaining.")
    print(f"DataMAIN Bal: {user['balance']:.2f}Mb remaining.")

    dashboard(phone)    


def buy_send_air_data(phone):
    print(f"\n\n{'='*45}")
    print(f"{'  Buy/Send Airtime/Data  ':=^45}")
    print(f"{'='*45}")

    print('''
    1. Buy/Send Airtime
    2. Buy/Send Data
    0. Go to menu
    #. Exit
    ''')
    
    choice= input('Enter your choice: ')

    if choice == '1':
        print(f"\n\n{'='*45}")
        print(f"{'  Buy/Send Airtime  ':=^45}")
        print(f"{'='*45}")

        print('''
    1. For self
    2. For others
    0. Go to menu
    #. Exit
    ''')
    
        choice = input("\nEnter choice: ")
    
        if choice == '1':
            amount = float(input("Enter amount: ₦"))
            recipient = phone

            if amount <= 0:
                print("\nAmount must be greater than zero!")
                buy_send_air_data(phone)

            elif amount > users[phone]['balance']:
                print("\nInsufficient funds!")
                buy_send_air_data(phone)

            else:
                print(f"\nSend ₦{amount:.2f} to {recipient}?")
                decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

                if decision == '1':
                    users[phone]['balance'] -= amount
                    if recipient == phone:
                        users[phone]['airtime'] += amount
                        transaction = {
                        "type": "Buy Airtime",
                        "amount": amount,
                        "recipient": recipient,
                        "date": time.strftime("%Y-%m-%d %H:%M:%S")
                    }
                    users[phone]['transactions'].append(transaction)
                    print(f"\nSuccess! ₦{amount:.2f} airtime purchased for {recipient}")
                    if recipient == phone:
                        print(f"New Airtime Balance: ₦{users[phone]['airtime']:.2f}")

                    dashboard(phone)

                elif decision == '2':
                    print("Transaction canceled")
                    buy_send_air_data(phone)
        
        elif choice == '2':
            amount = float(input("Enter amount: ₦"))
            recipient = input("Enter recipient phone number: ")

            if amount <= 0:
                print("\nAmount must be greater than zero!")
                buy_send_air_data(phone)

            elif amount > users[phone]['balance']:
                print("\nInsufficient funds!")
                buy_send_air_data(phone)

            else:
                print(f"\nSend ₦{amount:.2f} to {recipient}?")
                decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

                if decision == '1': 
                    users[phone]['balance'] -= amount
                    if recipient == phone:
                        users[phone]['airtime'] += amount
                    transaction = {
                        "type": "Airtime Purchase",
                        "amount": amount,
                        "recipient": recipient,
                        "date": time.strftime("%Y-%m-%d %H:%M:%S")
                    }
        
                    users[phone]['transactions'].append(transaction)
                    print(f"\nSuccess! ₦{amount:.2f} airtime purchased for {recipient}")
                    if recipient == phone:
                        print(f"New Airtime Balance: ₦{users[phone]['airtime']:.2f}")

                    dashboard(phone)  

                elif decision == '2':
                    print("Transaction canceled")
                    buy_send_air_data(phone) 

        elif choice == '0':
            print(f"\nThank you {phone} for using our service!")
            dashboard(phone)
    
        elif choice == '#':
            exit()

        else:
            print('Invalid input\n')  
            buy_send_air_data(phone)
    
    elif choice == '2':
        print(f"\n\n{'='*45}")
        print(f"{'  Buy/Send Data  ':=^45}")
        print(f"{'='*45}")
        
        print('''
    1. For self
    2. For others
    0. Go to menu
    #. Exit
    ''')
    
        choice = input("\nEnter choice: ")
    
        if choice == '1':
            data = float(input("Enter data amount: "))
            recipient = phone

            if data <= 0:
                print("\nAmount must be greater than zero!")
                buy_send_air_data(phone)

            elif data > users[phone]['data']:
                print("\nInsufficient funds!")
                buy_send_air_data(phone)
        
            else:
                print(f"\nSend {data:.2f}Mb to {recipient}?")
                decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

                if decision == '1':
                    users[phone]['data'] -= data
                    if recipient == phone:
                        users[phone]['data'] += data
                        transaction = {
                        "type": "Buy Data",
                        "data": data,
                        "recipient": recipient,
                        "date": time.strftime("%Y-%m-%d %H:%M:%S")
                    }
                    users[phone]['transactions'].append(transaction)
                    print(f"\nSuccess! {data:.2f}Mb data purchased for{recipient}")
                    if recipient == phone:
                        print(f"New Data Balance: {users[phone]['data']:.2f}Mb")

                    dashboard(phone)

                elif decision == '2':
                    print("Transaction canceled")
                    buy_send_air_data(phone)
        
        elif choice == '2':
            data = float(input("Enter data amount: "))
            recipient = input("Enter recipient phone number: ")

            if data <= 0:
                print("\nAmount must be greater than zero!")
                buy_send_air_data(phone)

            elif data > users[phone]['data']:
                print("\nInsufficient funds!")
                buy_send_air_data(phone)
        
            else:
                print(f"\nSend {data:.2f}Mb to {recipient}?")
                decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

                if decision == '1': 
                    users[phone]['data'] -= data
                    if recipient == phone:
                        users[phone]['data'] += data
                    transaction = {
                        "type": "Data Purchase",
                        "data": data,
                        "recipient": recipient,
                        "date": time.strftime("%Y-%m-%d %H:%M:%S")
                    }
        
                    users[phone]['transactions'].append(transaction)
                    print(f"\nSuccess! {data:.2f}Mb data purchased for {recipient}")
                    if recipient == phone:
                        print(f"New Data Balance: {users[phone]['data']:.2f}Mb")

                    dashboard(phone)  

                elif decision == '2':
                    print("Transaction canceled")
                    buy_send_air_data(phone) 

        elif choice == '0':
            print(f"\nThank you {phone} for using our service!")
            dashboard(phone)
    
        elif choice == '#':
            exit()

        else:
            print('Invalid input\n')  
            buy_send_air_data(phone)

    elif choice == '0':
        print(f"\nThank you {phone} for using our service!")
        dashboard(phone)
    
    elif choice == '#':
        exit()

    else:
        print('Invalid input\n')  
        buy_send_air_data(phone)

    dashboard(phone)


def view_transaction(phone):
    while True:
        print(f"\n{'='*45}")
        print(f"{'  TRANSACTION HISTORY  ':=^45}")
        print(f"{'='*45}")
        
        print('''\n
    1. View All Transactions
    2. View Airtime Transactions
    3. View Data Transactions
    0. Back to Menu
    #. Exit
    ''')
        
        choice = input("\nEnter choice: ").strip()
        
        if choice == '1':  # View All Transactions
            if not users[phone]['transactions']:
                print("\nNo transactions found")
            else:
                print("\n{:<25} {:<20} {:<15} {:<15}".format(
                    "Date/Time", "Type", "Amount", "Recipient"))
                print("-" * 75)
                
                for trans in users[phone]['transactions']:
                    amount = f"₦{trans.get('amount', 0):.2f}" if 'amount' in trans else f"{trans.get('data', 0):.2f}MB"
                    print("{:<25} {:<20} {:<15} {:<15}".format(
                        trans['date'],
                        trans['type'],
                        amount,
                        trans.get('recipient', 'Self')
                    ))
        
        elif choice == '2':  # View Airtime Transactions
            airtime_trans = [t for t in users[phone]['transactions'] if t['type'] in ['Send Airtime', 'Buy Airtime', 'Airtime Purchase']]
            
            if not airtime_trans:
                print("\nNo airtime transactions found")
            else:
                print("\n{:<25} {:<20} {:<15} {:<15}".format(
                    "Date/Time", "Type", "Amount", "Recipient"))
                print("-" * 75)
                
                for trans in airtime_trans:
                    print("{:<25} {:<20} ₦{:<14.2f} {:<15}".format(
                        trans['date'],
                        trans['type'],
                        trans['amount'],
                        trans.get('recipient', 'Self')
                    ))
        
        elif choice == '3':  # View Data Transactions
            data_trans = [t for t in users[phone]['transactions'] if t['type'] in ['Send Data', 'Data Purchase']]
            
            if not data_trans:
                print("\nNo data transactions found")
            else:
                print("\n{:<25} {:<20} {:<15} {:<15}".format(
                    "Date/Time", "Type", "Amount", "Recipient"))
                print("-" * 75)
                
                for trans in data_trans:
                    print("{:<25} {:<20} {:<15}MB {:<15}".format(
                        trans['date'],
                        trans['type'],
                        trans['data'],
                        trans.get('recipient', 'Self')
                    ))
        
        elif choice == '0':
            dashboard(phone)
        
        elif choice == '#':
            print(f"\nThank you {phone} for using our service!")
            exit()
        
        else:
            print("\nInvalid choice! Please try again")

        dashboard(phone)

if __name__ == "__main__":
    ussd_app()   

























# THIRD ATTEMPT - Before Modularization
# import time

# users = {
#     "1234567890": {
#         "pin": "1234",
#         "balance": 5000000.00,
#         "airtime": 1000.00,
#         "data": 1000.00, 
#         "transactions": []
#     }
# }

# def ussd_app():
#     print("\nWelcome to SQI Mobile Banking USSD App")
#     print("Dial *312# to continue")
    
#     # Simulate USSD dialing
#     ussd = input("\nUSSD: ").strip()

#     while ussd != '*312#':
#         user = input('Invalid ussd code!. \n\nPress enter to Try again or 1 to exit: ')
#         if user == '1':
#             print('Thank you for using our service!')
#             exit()

#         ussd = input('\nUSSD: ')    #kinda loopy
    
#     phone = input("\nEnter your phone number: ").strip()
    
#     if phone not in users:
#         user= input('Phone number not registered!. \n\nPress enter to Try again or 1 to exit: ')
#         if user == '1':
#             print('Thank you for using our service!')
#             exit()
        
#         phone = input("\nEnter your phone number: ").strip() #kinda loopy
    
    
#     pin = input("Enter your 4-digit PIN: ").strip()
    
#     # PIN verification
#     attempts = 3
#     while attempts > 0:
#         if pin != users[phone]['pin']:
#             attempts -= 1
#             print(f"\nIncorrect PIN! {attempts} attempts remaining")

#             pin = input("Enter your 4-digit PIN: ").strip() #kinda loopy
        
#         else:
#             print("\nAuthentication successful!")
#             dashboard(phone)            
    
#     print("\nToo many failed attempts. Try again later.")
#     print('Thank you for using our service!')
#     exit()            

#     dashboard(phone)


# def dashboard(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Dashboard  ':=^45}")
#     print(f"{'='*45}")
    
#     print("""
#     1. Data plan
#     2. Enjoy 4.5GB for N1000
#     3. Enjoy 7GB for N1500
#     4. Business Plans
#     5. XtraValue
#     6. Roaming/Int'l
#     7. Airtime & Data Balance
#     8. Buy/Send Airtime & Data
#     9. View Transactions
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         dataplan(phone)
#     elif user == '2':
#         plan45Gb(phone)
#     elif user == '3':
#         plan7Gb(phone)
#     elif user == '4':
#         bizplan(phone)
#     elif user == '5':
#         xtraval(phone)
#     elif user == '6':
#         roaming(phone)
#     elif user == '7':
#         air_data_bal(phone) 
#     elif user == '8':
#         buy_send_air_data(phone)    
#     elif user == '9':
#         view_transaction(phone) 
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         dashboard(phone)     #recursive function


# def dataplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Data Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. Daily plan
#     2. Weekly plan
#     3. Monthly plan
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         dailyplan(phone)
#     elif user == '2':
#         weeklyplan(phone)
#     elif user == '3':
#         monthlyplan(phone)
#     elif user == '0':
#         dashboard(phone)
#     else:
#         print(f"\nThank you {phone} for using our service!")
#         exit()


# def dailyplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Daily plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. 100Mb for ₦100
#     2. 1Gb for ₦300
#     3. 3.2Gb for ₦1000
#     0. Go to menu
#     #. Exit
#     """)
            
#     user = input('Choice: ').strip()

#     if user in ['1', '2', '3']:
#         plans = {
#     '1': ('100Mb', '₦100', '1 Day'),
#     '2': ('1Gb', '₦300', '1 Day'),                
#     '3': ('3.2Gb', '₦1000', '1 Day')
#     }
#         data, cost, duration = plans[user]
#         print(f'\nYou have successfully purchased {data} for {cost}. Duration: {duration}')
#         dailyplan(phone)

#     elif user == '0':
#         dashboard(phone)       

#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()        

#     else:
#         print('Invalid input\n')
#         dailyplan(phone) 

# def weeklyplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Weekly plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. 3.5Gb for ₦1500
#     2. 8.5Gb for ₦3000
#     3. 20Gb for ₦5000
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()

#     if user in ['1', '2', '3']:
#         plans = {
#     '1': ('3.5Gb', '₦1,500', '7 Days'),
#     '2': ('8.5Gb', '₦3,000', '7 Days'),                
#     '3': ('20Gb', '₦5,000', '7 Days')
#     }
#         data, cost, duration = plans[user]
#         print(f'\nYou have successfully purchased {data} for {cost}. Duration: {duration}')
#         weeklyplan(phone)

#     elif user == '0':
#         dashboard(phone)       

#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()        
            
#     else:
#         print('Invalid input\n')
#         weeklyplan(phone) 

# def monthlyplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Monthly plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. 1.5Gb for N1500
#     2. 5Gb for N3000
#     3. 15Gb for N7000
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()

#     if user in ['1', '2', '3']:
#         plans = {
#     '1': ('1.5Gb', '₦1,500', '30 Days'),
#     '2': ('5Gb', '₦3,000', '30 Days'),                
#     '3': ('15Gb', '₦7,000', '30 Days')
#     }
#         data, cost, duration = plans[user]
#         print(f'\nYou have successfully purchased {data} for {cost}. Duration: {duration}')
#         monthlyplan(phone)

#     elif user == '0':
#         dashboard(phone)       

#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()        
            
#     else:
#         print('Invalid input\n')
#         monthlyplan(phone)     


# def plan45Gb(phone):
#     print('You have successfully purchased 4.5Gb for N1000. Duration of 1 Day')
#     dashboard(phone)


# def plan7Gb(phone):
#     print('You have successfully purchased 7Gb for N1500. Duration of 1 Day')
#     dashboard(phone)


# def bizplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Business Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. BizPlus Bundles & VAS
#     2. Broadband Bundles
#     3. Enterprise Wifi Bundles
#     4. Data Coupon
#     0. Go to menu
#     #. Exit
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         bizPlus(phone)
#     elif user == '2':
#         broadband(phone)
#     elif user == '3':
#         enterprise(phone)
#     elif user == '4':
#         coupon(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         bizplan(phone)    

# def bizPlus(phone):
#         print(f"\n\n{'='*45}")
#         print(f"{'  BizPlus Bundles & VAS  ':=^45}")
#         print(f"{'='*45}")

#         print("""
#     1. Special Data Bundles
#     2. Update BizPlus VAS Elements
#     0. Go to menu
#     #. Exit
#     """)
            
#         user = input('Choice: ').strip()
#         if user == '1':
#             print('You have successfully purchased 1.4GMb for N600. Duration of 3 Day')  
#             dashboard(phone)
#         elif user == '2':
#             print('You have successfully purchased 2.1Gb for N900. Duration of 7 Day')
#             dashboard(phone)    
#         elif user == '0':
#             dashboard(phone)                  
#         elif user == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
#         else:
#             print('Invalid input\n')
#             bizPlus(phone)    

# def broadband(phone):
#         print(f"\n\n{'='*45}")
#         print(f"{'  Broadband Bundles  ':=^45}")
#         print(f"{'='*45}")

#         print("""
#     1. Capped Plans
#     2. Unlimited Plans
#     3. Broadband Points Balance
#     0. Go to menu
#     #. Exit
#     """)

#         user = input('Choice: ').strip()
#         if user == '1':
#             print('You have successfully purchased 30Gb for N9000. Duration of 30 Days')  
#             dashboard(phone)
#         elif user == '2':
#             print('You have successfully purchased Silver - Monthly FUP N30000. Duration of 30 Days')
#             dashboard(phone)
#         elif user == '3':
#             print('You have successfully purchased Ruby - Monthly FUP N45000. Duration of 30 Days')
#             dashboard(phone)
#         elif user == '0':
#             dashboard(phone)                  
#         elif user == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
#         else:
#             print('Invalid input\n')
#             broadband(phone)    

# def enterprise(phone):
#         print(f"\n\n{'='*45}")
#         print(f"{'  Enterprise Wifi Bundles  ':=^45}")
#         print(f"{'='*45}")

#         print("""
#     1. Basic Plan (Indoor)
#     2. Advanced Plan (Indoor_512 users)
#     3. Advanced Plan (Indoor_256 users)
#     0. Go to menu
#     #. Exit
#     """)

#         user = input('Choice: ').strip()
#         if user == '1':
#             print('You have successfully purchased 500Gb for N58000. Duration of 30 Days')  
#             dashboard(phone)
#         elif user == '2':
#             print('You have successfully purchased 500Gb for N61000. Duration of 30 Days')
#             dashboard(phone)
#         elif user == '3':
#             print('You have successfully purchased 300Gb for N54000. Duration of 30 Days')
#             dashboard(phone)
#         elif user == '0':
#             dashboard(phone)                  
#         elif user == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
#         else:
#             print('Invalid input\n')
#             enterprise(phone)  

# def coupon(phone):
#         print(f"\n\n{'='*45}")
#         print(f"{'   Coupons  ':=^45}")
#         print(f"{'='*45}")

#         print("""
#     1. Redeem Data Coupon
#     2. Data Coupon Status
#     0. Go to menu
#     #. Exit
#     """)

#         user = input('Choice: ').strip()
#         if user == '1':
#             coupon = int(input('Enter Coupon Code: '))
#             print(f'You have {coupon}% discount on purchase')  
#             dashboard(phone)
#         elif user == '2':
#             coupon = int(input('Enter Coupon Code: '))
#             if coupon < 0:
#                 print(f'Your {coupon}% discount coupon is inactive')
#                 coupon(phone)
            
#             if coupon <= 100:
#                 print(f'Your {coupon}% discount coupon is active')
#                 coupon(phone)
                
#             else:
#                 print('Invalid coupon\n')
#                 coupon(phone)
#         elif user == '0':
#             dashboard(phone)                  
#         elif user == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
#         else:
#             print('Invalid input\n')
#             coupon(phone)


# def xtraval(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  XtraValue Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. XtraData
#     2. XtraTalk
#     3. Value Data
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         xtraData(phone)
#     elif user == '2':
#         xtraTalk(phone)
#     elif user == '3':
#         valdata(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         xtraval(phone) 

# def xtraData(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  XtraData plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. XtraData 500
#     2. XtraData 1500
#     3. XtraData 3000
#     0. Go to menu
#     #. Exit
#     """) 
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         xtraData500(phone)
#     elif user == '2':
#         xtraData1500(phone)
#     elif user == '3':
#         xtraData3000(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         xtraData(phone)

# def xtraData500(phone):
#     print('You have successfully purchased 7days 600MB +2mins +2 SMS') 
#     dashboard(phone) 

# def xtraData1500(phone):
#     print('You have successfully purchased 30days 6GB +17mins +5 SMS') 
#     dashboard(phone) 

# def xtraData3000(phone):
#     print('You have successfully received N8,500 & 1GB for 30days @N2,000')
#     dashboard(phone) 


# def xtraTalk(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  XtraTalk Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. XtraTalk 500
#     2. XtraTalk 1500
#     3. XtraTalk 3000
#     0. Go to menu
#     #. Exit
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         xtraTalk500(phone)
#     elif user == '2':
#         xtraTalk1500(phone)
#     elif user == '3':
#         xtraTalk3000(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         xtraTalk(phone) 

# def xtraTalk500(phone):
#     print('You have successfully purchased 30days 300MB @N5,000')  
#     dashboard(phone) 

# def xtraTalk1500(phone):
#     print('You have successfully purchased 30days 650MB @N10,000') 
#     dashboard(phone) 

# def xtraTalk3000(phone):
#     print('You have successfully received N17,500 & 1GB for 30days @N3,500')
#     dashboard(phone) 


# def valdata(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Value Data Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. 6.75GB at N3,000
#     2. 14.5GB at N5,000
#     0. Go to menu
#     #. Exit
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 6.75GB at N3,000 for 30days')
#         dashboard(phone)  
#     elif user == '2':
#         print('You have successfully purchased 14.5GB at N5,000 for 30days') 
#         dashboard(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         valdata(phone) 


# def roaming(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Roaming/Intg\'l Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. TravelPass plan
#     2. Data Hybrid
#     3. Premium Data Roaming
#     0. Go to menu
#     #. Exit
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         travelPass(phone)
#     elif user == '2':
#         datahybrid(phone)
#     elif user == '3':
#         premiumdata(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         roaming(phone) 

# def travelPass(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  TravelPass plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. Daily
#     2. Weekly
#     3. Monthly
#     0. Go to menu
#     #. Exit
#     """)
            
#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 1day(Voice+Data) 10mins/20SMS +250MB @N5,000')  
#         dashboard(phone) 
#     elif user == '2':
#         print('You have successfully purchased 7days(Voice) 50mins/100SMS +250MB @N10,000')
#         dashboard(phone) 
#     elif user == '3':
#         print('You have successfully purchased 30days 5GB Data @N40,000')
#         dashboard(phone) 
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         travelPass(phone)     #recursive function  

# def datahybrid(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Data Hybrid  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. Eligible Bundle 
#     2. Eligible Destinations
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 7Gb for N3500. Duration of 1 Days')  
#         dashboard(phone)
#     elif user == '2':
#         print('1. UAE(DU, Etisalat)')
#         choice = input('\nEnter choice: ')
#         if choice == '1':
#             print('You have successfully purchased 7Gb for N3500. Duration of 1 Days for Etisalat, DU.')
#             dashboard(phone)
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         datahybrid(phone)    

# def premiumdata(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Premium Data Roaming  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. Activate
#     2. Deactivate
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         print('Your Premium Data Roaming Data Plan as been activated') 
#         dashboard(phone)  
#     elif user == '2':
#         print('Your Premium Data Roaming Data Plan as been deactivated') 
#         dashboard(phone) 
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         premiumdata(phone)  


# def air_data_bal(phone): 
#     print(f"\n\n{'='*45}")
#     print(f"{'  Check Balance  ':=^45}")
#     print(f"{'='*45}")

#     user = users[phone]

#     print(f"\nSmartTALK Main Bal: ₦{user['balance']:.2f} remaining.")
#     print(f"TALKtime Bal: ₦{user['balance']:.2f} remaining.")
#     print(f"DataMAIN Bal: {user['balance']:.2f}Mb remaining.")

#     dashboard(phone)    


# def buy_send_air_data(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Buy/Send Airtime/Data  ':=^45}")
#     print(f"{'='*45}")

#     print('''
#     1. Buy/Send Airtime
#     2. Buy/Send Data
#     0. Go to menu
#     #. Exit
#     ''')
    
#     choice= input('Enter your choice: ')

#     if choice == '1':
#         print(f"\n\n{'='*45}")
#         print(f"{'  Buy/Send Airtime  ':=^45}")
#         print(f"{'='*45}")

#         print('''
#     1. For self
#     2. For others
#     0. Go to menu
#     #. Exit
#     ''')
    
#         choice = input("\nEnter choice: ")
    
#         if choice == '1':
#             amount = float(input("Enter amount: ₦"))
#             recipient = phone

#             if amount <= 0:
#                 print("\nAmount must be greater than zero!")
#                 buy_send_air_data(phone)

#             elif amount > users[phone]['balance']:
#                 print("\nInsufficient funds!")
#                 buy_send_air_data(phone)

#             else:
#                 print(f"\nSend ₦{amount:.2f} to {recipient}?")
#                 decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

#                 if decision == '1':
#                     users[phone]['balance'] -= amount
#                     if recipient == phone:
#                         users[phone]['airtime'] += amount
#                         transaction = {
#                         "type": "Buy Airtime",
#                         "amount": amount,
#                         "recipient": recipient,
#                         "date": time.strftime("%Y-%m-%d %H:%M:%S")
#                     }
#                     users[phone]['transactions'].append(transaction)
#                     print(f"\nSuccess! ₦{amount:.2f} airtime purchased for {recipient}")
#                     if recipient == phone:
#                         print(f"New Airtime Balance: ₦{users[phone]['airtime']:.2f}")

#                     dashboard(phone)

#                 elif decision == '2':
#                     print("Transaction canceled")
#                     buy_send_air_data(phone)
        
#         elif choice == '2':
#             amount = float(input("Enter amount: ₦"))
#             recipient = input("Enter recipient phone number: ")

#             if amount <= 0:
#                 print("\nAmount must be greater than zero!")
#                 buy_send_air_data(phone)

#             elif amount > users[phone]['balance']:
#                 print("\nInsufficient funds!")
#                 buy_send_air_data(phone)

#             else:
#                 print(f"\nSend ₦{amount:.2f} to {recipient}?")
#                 decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

#                 if decision == '1': 
#                     users[phone]['balance'] -= amount
#                     if recipient == phone:
#                         users[phone]['airtime'] += amount
#                     transaction = {
#                         "type": "Airtime Purchase",
#                         "amount": amount,
#                         "recipient": recipient,
#                         "date": time.strftime("%Y-%m-%d %H:%M:%S")
#                     }
        
#                     users[phone]['transactions'].append(transaction)
#                     print(f"\nSuccess! ₦{amount:.2f} airtime purchased for {recipient}")
#                     if recipient == phone:
#                         print(f"New Airtime Balance: ₦{users[phone]['airtime']:.2f}")

#                     dashboard(phone)  

#                 elif decision == '2':
#                     print("Transaction canceled")
#                     buy_send_air_data(phone) 

#         elif choice == '0':
#             print(f"\nThank you {phone} for using our service!")
#             dashboard(phone)
    
#         elif choice == '#':
#             exit()

#         else:
#             print('Invalid input\n')  
#             buy_send_air_data(phone)
    
#     elif choice == '2':
#         print(f"\n\n{'='*45}")
#         print(f"{'  Buy/Send Data  ':=^45}")
#         print(f"{'='*45}")
        
#         print('''
#     1. For self
#     2. For others
#     0. Go to menu
#     #. Exit
#     ''')
    
#         choice = input("\nEnter choice: ")
    
#         if choice == '1':
#             data = float(input("Enter data amount: "))
#             recipient = phone

#             if data <= 0:
#                 print("\nAmount must be greater than zero!")
#                 buy_send_air_data(phone)

#             elif data > users[phone]['data']:
#                 print("\nInsufficient funds!")
#                 buy_send_air_data(phone)
        
#             else:
#                 print(f"\nSend {data:.2f}Mb to {recipient}?")
#                 decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

#                 if decision == '1':
#                     users[phone]['data'] -= data
#                     if recipient == phone:
#                         users[phone]['data'] += data
#                         transaction = {
#                         "type": "Buy Data",
#                         "data": data,
#                         "recipient": recipient,
#                         "date": time.strftime("%Y-%m-%d %H:%M:%S")
#                     }
#                     users[phone]['transactions'].append(transaction)
#                     print(f"\nSuccess! {data:.2f}Mb data purchased for{recipient}")
#                     if recipient == phone:
#                         print(f"New Data Balance: {users[phone]['data']:.2f}Mb")

#                     dashboard(phone)

#                 elif decision == '2':
#                     print("Transaction canceled")
#                     buy_send_air_data(phone)
        
#         elif choice == '2':
#             data = float(input("Enter data amount: "))
#             recipient = input("Enter recipient phone number: ")

#             if data <= 0:
#                 print("\nAmount must be greater than zero!")
#                 buy_send_air_data(phone)

#             elif data > users[phone]['data']:
#                 print("\nInsufficient funds!")
#                 buy_send_air_data(phone)
        
#             else:
#                 print(f"\nSend {data:.2f}Mb to {recipient}?")
#                 decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

#                 if decision == '1': 
#                     users[phone]['data'] -= data
#                     if recipient == phone:
#                         users[phone]['data'] += data
#                     transaction = {
#                         "type": "Data Purchase",
#                         "data": data,
#                         "recipient": recipient,
#                         "date": time.strftime("%Y-%m-%d %H:%M:%S")
#                     }
        
#                     users[phone]['transactions'].append(transaction)
#                     print(f"\nSuccess! {data:.2f}Mb data purchased for {recipient}")
#                     if recipient == phone:
#                         print(f"New Data Balance: {users[phone]['data']:.2f}Mb")

#                     dashboard(phone)  

#                 elif decision == '2':
#                     print("Transaction canceled")
#                     buy_send_air_data(phone) 

#         elif choice == '0':
#             print(f"\nThank you {phone} for using our service!")
#             dashboard(phone)
    
#         elif choice == '#':
#             exit()

#         else:
#             print('Invalid input\n')  
#             buy_send_air_data(phone)

#     elif choice == '0':
#         print(f"\nThank you {phone} for using our service!")
#         dashboard(phone)
    
#     elif choice == '#':
#         exit()

#     else:
#         print('Invalid input\n')  
#         buy_send_air_data(phone)

#     dashboard(phone)


# def view_transaction(phone):
#     while True:
#         print(f"\n{'='*45}")
#         print(f"{'  TRANSACTION HISTORY  ':=^45}")
#         print(f"{'='*45}")
        
#         print('''\n
#     1. View All Transactions
#     2. View Airtime Transactions
#     3. View Data Transactions
#     0. Back to Menu
#     #. Exit
#     ''')
        
#         choice = input("\nEnter choice: ").strip()
        
#         if choice == '1':  # View All Transactions
#             if not users[phone]['transactions']:
#                 print("\nNo transactions found")
#             else:
#                 print("\n{:<25} {:<20} {:<15} {:<15}".format(
#                     "Date/Time", "Type", "Amount", "Recipient"))
#                 print("-" * 75)
                
#                 for trans in users[phone]['transactions']:
#                     amount = f"₦{trans.get('amount', 0):.2f}" if 'amount' in trans else f"{trans.get('data', 0):.2f}MB"
#                     print("{:<25} {:<20} {:<15} {:<15}".format(
#                         trans['date'],
#                         trans['type'],
#                         amount,
#                         trans.get('recipient', 'Self')
#                     ))
        
#         elif choice == '2':  # View Airtime Transactions
#             airtime_trans = [t for t in users[phone]['transactions'] if t['type'] in ['Send Airtime', 'Buy Airtime', 'Airtime Purchase']]
            
#             if not airtime_trans:
#                 print("\nNo airtime transactions found")
#             else:
#                 print("\n{:<25} {:<20} {:<15} {:<15}".format(
#                     "Date/Time", "Type", "Amount", "Recipient"))
#                 print("-" * 75)
                
#                 for trans in airtime_trans:
#                     print("{:<25} {:<20} ₦{:<14.2f} {:<15}".format(
#                         trans['date'],
#                         trans['type'],
#                         trans['amount'],
#                         trans.get('recipient', 'Self')
#                     ))
        
#         elif choice == '3':  # View Data Transactions
#             data_trans = [t for t in users[phone]['transactions'] if t['type'] in ['Send Data', 'Data Purchase']]
            
#             if not data_trans:
#                 print("\nNo data transactions found")
#             else:
#                 print("\n{:<25} {:<20} {:<15} {:<15}".format(
#                     "Date/Time", "Type", "Amount", "Recipient"))
#                 print("-" * 75)
                
#                 for trans in data_trans:
#                     print("{:<25} {:<20} {:<15}MB {:<15}".format(
#                         trans['date'],
#                         trans['type'],
#                         trans['data'],
#                         trans.get('recipient', 'Self')
#                     ))
        
#         elif choice == '0':
#             dashboard(phone)
        
#         elif choice == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
        
#         else:
#             print("\nInvalid choice! Please try again")

#         dashboard(phone)

# if __name__ == "__main__":
#     ussd_app()   


'''SQI = USSD('SQI\'s Network')
SQI.home()'''

















# SECOND ATTEMPT - Issue with view transaction
# import time

# users = {
#     "1234567890": {
#         "pin": "1234",
#         "balance": 5000000.00,
#         "airtime": 1000.00,
#         "data": 1000.00, 
#         "transactions": []
#     }
# }

# def ussd_app():
#     print("\nWelcome to SQI Mobile Banking USSD App")
#     print("Dial *312# to continue")
    
#     # Simulate USSD dialing
#     ussd = input("\nUSSD: ").strip()

#     while ussd != '*312#':
#         user = input('Invalid ussd code!. \n\nPress enter to Try again or 1 to exit: ')
#         if user == '1':
#             print('Thank you for using our service!')
#             exit()

#         ussd = input('\nUSSD: ')    #kinda loopy
    
#     phone = input("\nEnter your phone number: ").strip()
    
#     if phone not in users:
#         user= input('Phone number not registered!. \n\nPress enter to Try again or 1 to exit: ')
#         if user == '1':
#             print('Thank you for using our service!')
#             exit()
        
#         phone = input("\nEnter your phone number: ").strip() #kinda loopy
    
    
#     pin = input("Enter your 4-digit PIN: ").strip()
    
#     # PIN verification
#     attempts = 3
#     while attempts > 0:
#         # pin = input("Enter your 4-digit PIN: ").strip()
#         if pin != users[phone]['pin']:
#             attempts -= 1
#             print(f"\nIncorrect PIN! {attempts} attempts remaining")

#             pin = input("Enter your 4-digit PIN: ").strip() #kinda loopy
        
#         else:
#             print("\nAuthentication successful!")
#             dashboard(phone)            
    
#     print("\nToo many failed attempts. Try again later.")
#     print('Thank you for using our service!')
#     exit()            

#     dashboard(phone)


# def dashboard(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Dashboard  ':=^45}")
#     print(f"{'='*45}")
    
#     print("""
#     1. Data plan
#     2. Enjoy 4.5GB for N1000
#     3. Enjoy 7GB for N1500
#     4. Business Plans
#     5. XtraValue
#     6. Roaming/Int'l
#     7. Airtime & Data Balance
#     8. Send Airtime & Data
#     9. Buy Airtime & Data
#     0. View Transactions
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         dataplan(phone)
#     elif user == '2':
#         plan45Gb(phone)
#     elif user == '3':
#         plan7Gb(phone)
#     elif user == '4':
#         bizplan(phone)
#     elif user == '5':
#         xtraval(phone)
#     elif user == '6':
#         roaming(phone)
#     elif user == '7':
#         air_data_bal(phone) 
#     elif user == '8':
#         snd_air_data(phone)  
#     elif user == '9':
#         buy_air_data(phone)    
#     elif user == '0':
#         view_transaction(phone) 
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         dashboard(phone)     #recursive function


# def dataplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Data Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. Daily plan
#     2. Weekly plan
#     3. Monthly plan
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         dailyplan(phone)
#     elif user == '2':
#         weeklyplan(phone)
#     elif user == '3':
#         monthlyplan(phone)
#     elif user == '0':
#         dashboard(phone)
#     else:
#         print(f"\nThank you {phone} for using our service!")
#         exit()

# def dailyplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Daily plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. 100Mb for N100
#     2. 1Gb for N300
#     3. 3.2Gb for N1000
#     0. Go to menu
#     #. Exit
#     """)
            
#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 100Mb for N100. Duration of 1 Day')  
#         dashboard(phone)
#     elif user == '2':
#         print('You have successfully purchased 1Gb for N300. Duration of 1 Day')
#         dashboard(phone)
#     elif user == '3':
#         print('You have successfully purchased 3.2Gb for N1000. Duration of 1 Day')
#         dashboard(phone)
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()            
#     else:
#         print('Invalid input\n')
#         dailyplan(phone) 

# def weeklyplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Weekly plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. 3.5Gb for N1500
#     2. 8.5Gb for N3000
#     3. 20Gb for N5000
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 3.5Gb for N1500. Duration of 1 Days')  
#         dashboard(phone)
#     elif user == '2':
#         print('You have successfully purchased 8.5Gb for N3000. Duration of 1 Days')
#         dashboard(phone)
#     elif user == '3':
#         print('You have successfully purchased 20Gb for N5000. Duration of 1 Days')
#         dashboard(phone)
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         weeklyplan(phone)  

# def monthlyplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Monthly plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. 1.5Gb for N1500
#     2. 5Gb for N3000
#     3. 15Gb for N7000
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 1.5Gb for N1500. Duration of 30 Days')  
#         dashboard(phone)
#     elif user == '2':
#         print('You have successfully purchased 5Gb for N3000. Duration of 30 Days')
#         dashboard(phone)
#     elif user == '3':
#         print('You have successfully purchased 15Gb for N7000. Duration of 30 Days')
#         dashboard(phone)
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         monthlyplan(phone)    


# def plan45Gb(phone):
#     print('You have successfully purchased 4.5Gb for N1000. Duration of 1 Day')
#     dashboard(phone)


# def plan7Gb(phone):
#     print('You have successfully purchased 7Gb for N1500. Duration of 1 Day')
#     dashboard(phone)


# def bizplan(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Business Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. BizPlus Bundles & VAS
#     2. Broadband Bundles
#     3. Enterprise Wifi Bundles
#     4. Data Coupon
#     0. Go to menu
#     #. Exit
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         bizPlus(phone)
#     elif user == '2':
#         broadband(phone)
#     elif user == '3':
#         enterprise(phone)
#     elif user == '4':
#         coupon(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         bizplan(phone)    

# def bizPlus(phone):
#         print(f"\n\n{'='*45}")
#         print(f"{'  BizPlus Bundles & VAS  ':=^45}")
#         print(f"{'='*45}")

#         print("""
#     1. Special Data Bundles
#     2. Update BizPlus VAS Elements
#     0. Go to menu
#     #. Exit
#     """)
            
#         user = input('Choice: ').strip()
#         if user == '1':
#             print('You have successfully purchased 1.4GMb for N600. Duration of 3 Day')  
#             dashboard(phone)
#         elif user == '2':
#             print('You have successfully purchased 2.1Gb for N900. Duration of 7 Day')
#             dashboard(phone)    
#         elif user == '0':
#             dashboard(phone)                  
#         elif user == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
#         else:
#             print('Invalid input\n')
#             bizPlus(phone)     #recursive function  

# def broadband(phone):
#         print(f"\n\n{'='*45}")
#         print(f"{'  Broadband Bundles  ':=^45}")
#         print(f"{'='*45}")

#         print("""
#     1. Capped Plans
#     2. Unlimited Plans
#     3. Broadband Points Balance
#     0. Go to menu
#     #. Exit
#     """)

#         user = input('Choice: ').strip()
#         if user == '1':
#             print('You have successfully purchased 30Gb for N9000. Duration of 30 Days')  
#             dashboard(phone)
#         elif user == '2':
#             print('You have successfully purchased Silver - Monthly FUP N30000. Duration of 30 Days')
#             dashboard(phone)
#         elif user == '3':
#             print('You have successfully purchased Ruby - Monthly FUP N45000. Duration of 30 Days')
#             dashboard(phone)
#         elif user == '0':
#             dashboard(phone)                  
#         elif user == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
#         else:
#             print('Invalid input\n')
#             broadband(phone)    

# def enterprise(phone):
#         print(f"\n\n{'='*45}")
#         print(f"{'  Enterprise Wifi Bundles  ':=^45}")
#         print(f"{'='*45}")

#         print("""
#     1. Basic Plan (Indoor)
#     2. Advanced Plan (Indoor_512 users)
#     3. Advanced Plan (Indoor_256 users)
#     0. Go to menu
#     #. Exit
#     """)

#         user = input('Choice: ').strip()
#         if user == '1':
#             print('You have successfully purchased 500Gb for N58000. Duration of 30 Days')  
#             dashboard(phone)
#         elif user == '2':
#             print('You have successfully purchased 500Gb for N61000. Duration of 30 Days')
#             dashboard(phone)
#         elif user == '3':
#             print('You have successfully purchased 300Gb for N54000. Duration of 30 Days')
#             dashboard(phone)
#         elif user == '0':
#             dashboard(phone)                  
#         elif user == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
#         else:
#             print('Invalid input\n')
#             enterprise(phone)  

# def coupon(phone):
#         print(f"\n\n{'='*45}")
#         print(f"{'   Coupons  ':=^45}")
#         print(f"{'='*45}")

#         print("""
#     1. Redeem Data Coupon
#     2. Data Coupon Status
#     0. Go to menu
#     #. Exit
#     """)

#         user = input('Choice: ').strip()
#         if user == '1':
#             coupon = int(input('Enter Coupon Code: '))
#             print(f'You have {coupon}% discount on purchase')  
#             dashboard(phone)
#         elif user == '2':
#             coupon = int(input('Enter Coupon Code: '))
#             if coupon < 0:
#                 print(f'Your {coupon}% discount coupon is inactive')
#                 coupon(phone)
            
#             if coupon <= 100:
#                 print(f'Your {coupon}% discount coupon is active')
#                 coupon(phone)
                
#             else:
#                 print('Invalid coupon\n')
#                 coupon(phone)
#         elif user == '0':
#             dashboard(phone)                  
#         elif user == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
#         else:
#             print('Invalid input\n')
#             coupon(phone)


# def xtraval(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  XtraValue Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. XtraData
#     2. XtraTalk
#     3. Value Data
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         xtraData(phone)
#     elif user == '2':
#         xtraTalk(phone)
#     elif user == '3':
#         valdata(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         xtraval(phone) 

# def xtraData(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  XtraData plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. XtraData 500
#     2. XtraData 1500
#     3. XtraData 3000
#     0. Go to menu
#     #. Exit
#     """) 
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         xtraData500(phone)
#     elif user == '2':
#         xtraData1500(phone)
#     elif user == '3':
#         xtraData3000(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         xtraData(phone)

# def xtraData500(phone):
#     print('You have successfully purchased 7days 600MB +2mins +2 SMS') 
#     dashboard(phone) 

# def xtraData1500(phone):
#     print('You have successfully purchased 30days 6GB +17mins +5 SMS') 
#     dashboard(phone) 

# def xtraData3000(phone):
#     print('You have successfully received N8,500 & 1GB for 30days @N2,000')
#     dashboard(phone) 


# def xtraTalk(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  XtraTalk Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. XtraTalk 500
#     2. XtraTalk 1500
#     3. XtraTalk 3000
#     0. Go to menu
#     #. Exit
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         xtraTalk500(phone)
#     elif user == '2':
#         xtraTalk1500(phone)
#     elif user == '3':
#         xtraTalk3000(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         xtraTalk(phone) 

# def xtraTalk500(phone):
#     print('You have successfully purchased 30days 300MB @N5,000')  
#     dashboard(phone) 

# def xtraTalk1500(phone):
#     print('You have successfully purchased 30days 650MB @N10,000') 
#     dashboard(phone) 

# def xtraTalk3000(phone):
#     print('You have successfully received N17,500 & 1GB for 30days @N3,500')
#     dashboard(phone) 


# def valdata(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Value Data Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. 6.75GB at N3,000
#     2. 14.5GB at N5,000
#     0. Go to menu
#     #. Exit
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 6.75GB at N3,000 for 30days')
#         dashboard(phone)  
#     elif user == '2':
#         print('You have successfully purchased 14.5GB at N5,000 for 30days') 
#         dashboard(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         valdata(phone) 


# def roaming(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Roaming/Intg\'l Plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. TravelPass plan
#     2. Data Hybrid
#     3. Premium Data Roaming
#     0. Go to menu
#     #. Exit
#     """)
    
#     user = input('Choice: ').strip()
#     if user == '1':
#         travelPass(phone)
#     elif user == '2':
#         datahybrid(phone)
#     elif user == '3':
#         premiumdata(phone)
#     elif user == '0':
#         dashboard(phone)     
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         roaming(phone) 

# def travelPass(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  TravelPass plan  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. Daily
#     2. Weekly
#     3. Monthly
#     0. Go to menu
#     #. Exit
#     """)
            
#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 1day(Voice+Data) 10mins/20SMS +250MB @N5,000')  
#         dashboard(phone) 
#     elif user == '2':
#         print('You have successfully purchased 7days(Voice) 50mins/100SMS +250MB @N10,000')
#         dashboard(phone) 
#     elif user == '3':
#         print('You have successfully purchased 30days 5GB Data @N40,000')
#         dashboard(phone) 
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         travelPass(phone)     #recursive function  

# def datahybrid(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Data Hybrid  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. Eligible Bundle 
#     2. Eligible Destinations
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         print('You have successfully purchased 7Gb for N3500. Duration of 1 Days')  
#         dashboard(phone)
#     elif user == '2':
#         print('1. UAE(DU, Etisalat)')
#         choice = input('\nEnter choice: ')
#         if choice == '1':
#             print('You have successfully purchased 7Gb for N3500. Duration of 1 Days for Etisalat, DU.')
#             dashboard(phone)
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         datahybrid(phone)    

# def premiumdata(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Premium Data Roaming  ':=^45}")
#     print(f"{'='*45}")

#     print("""
#     1. Activate
#     2. Deactivate
#     0. Go to menu
#     #. Exit
#     """)

#     user = input('Choice: ').strip()
#     if user == '1':
#         print('Your Premium Data Roaming Data Plan as been activated') 
#         dashboard(phone)  
#     elif user == '2':
#         print('Your Premium Data Roaming Data Plan as been deactivated') 
#         dashboard(phone) 
#     elif user == '0':
#         dashboard(phone)                  
#     elif user == '#':
#         print(f"\nThank you {phone} for using our service!")
#         exit()
#     else:
#         print('Invalid input\n')
#         premiumdata(phone)  


# def air_data_bal(phone): 
#     print(f"\n\n{'='*45}")
#     print(f"{'  Check Balance  ':=^45}")
#     print(f"{'='*45}")

#     print(f"\nSmartTALK Main Bal: ₦{users[phone]['balance']:.2f} remaining.")
#     print(f"TALKtime Bal: ₦{users[phone]['balance']:.2f} remaining.")
#     print(f"DataMAIN Bal: {users[phone]['balance']:.2f}Mb remaining.")
#     print(f"SmartLOAN Bal: ₦{users[phone]['balance']:.2f} remaining.")

#     dashboard(phone)


# def snd_air_data(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Send Money  ':=^45}")
#     print(f"{'='*45}")
    
#     recipient = input("Enter recipient phone number: ")

#     print('''
#     1. Send Airtime
#     2. Send Data
#     0. Go to menu
#     #. Exit
#     ''')
    
#     choice= input('Enter your choice: ')

#     if choice == '1':
#         print(f"\n\n{'='*45}")
#         print(f"{'  Send Airtime  ':=^45}")
#         print(f"{'='*45}")

#         amount = float(input("Enter amount: ₦"))
    
#         if amount <= 0:
#             print("\nAmount must be greater than zero!")
#             snd_air_data(phone)
#         elif amount > users[phone]['balance']:
#             print("\nInsufficient funds!")
#             snd_air_data(phone)
#         else:
#             # Confirm transaction
#             print(f"\nSend ₦{amount:.2f} to {recipient}?")
#             decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

#             if decision == '1':
#                 users[phone]['balance'] -= amount
#                 transaction = {
#                     "type": "Send Airtime",
#                     "amount": amount,
#                     "recipient": recipient,
#                     "date": time.strftime("%Y-%m-%d %H:%M:%S")
#                 }
#                 users[phone]['transactions'].append(transaction)
#                 print(f"\nSuccess! ₦{amount:.2f} sent to {recipient}")
#                 print(f"New Balance: ₦{users[phone]['balance']:.2f}")
#                 dashboard(phone)

#             elif decision == '2':
#                 print("Transaction canceled")
#                 dashboard(phone)

#             else:
#                 print("Invalid input")
#                 snd_air_data(phone)
    
#     elif choice == '2':
#         print(f"\n\n{'='*45}")
#         print(f"{'  Send Data  ':=^45}")
#         print(f"{'='*45}")

#         data = float(input("\nEnter data amount: "))
    
    
#         if data <= 0:
#             print("\nAmount must be greater than zero!")
#             snd_air_data(phone)
#         elif data > users[phone]['data']:
#             print("Insufficient data!")
#             snd_air_data(phone)
#         else:
#             # Confirm transaction
#             print(f"\nSend {data:.2f}Mb to {recipient}?")
#             decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

#             if decision == '1':
#                 users[phone]['data'] -= data
#                 transaction = {
#                     "type": "Send Data",
#                     "data": data,
#                     "recipient": recipient,
#                     "date": time.strftime("%Y-%m-%d %H:%M:%S")
#                 }
#                 users[phone]['transactions'].append(transaction)
#                 print(f"\nSuccess! {data:.2f}Mb sent to {recipient}")
#                 print(f"New Data Balance: {users[phone]['data']:.2f}Mb")
#                 dashboard(phone)

#             elif decision == '2':
#                 print("Transaction canceled")
#                 dashboard(phone)

#             else:
#                 print("Invalid input")
#                 snd_air_data(phone)


#     elif choice == '0':
#         print(f"\nThank you {phone} for using our service!")
#         dashboard(phone)
    
#     elif choice == '#':
#         exit()

#     else:
#         print('Invalid input\n')    
#         snd_air_data(phone)


# def buy_air_data(phone):
#     print(f"\n\n{'='*45}")
#     print(f"{'  Buy Airtime  ':=^45}")
#     print(f"{'='*45}")
    
#     print('''
#     1. For self
#     2. For others
#     0. Go to menu
#     #. Exit
#     ''')
    
#     choice = input("\nEnter choice: ")
    
#     if choice == '1':
#         amount = float(input("Enter amount: ₦"))
#         recipient = phone

#         if amount <= 0:
#             print("\nAmount must be greater than zero!")
#             buy_air_data(phone)

#         elif amount > users[phone]['balance']:
#             print("\nInsufficient funds!")
#             buy_air_data(phone)
        
#         else:
#             print(f"\nSend ₦{amount:.2f} to {recipient}?")
#             decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

#             if decision == '1':
#                 users[phone]['balance'] -= amount
#                 if recipient == phone:
#                     users[phone]['airtime'] += amount
#                     transaction = {
#                     "type": "Buy Airtime",
#                     "amount": amount,
#                     "recipient": recipient,
#                     "date": time.strftime("%Y-%m-%d %H:%M:%S")
#                 }
#                 users[phone]['transactions'].append(transaction)
#                 print(f"\nSuccess! ₦{amount:.2f} airtime purchased for {recipient}")
#                 if recipient == phone:
#                     print(f"New Airtime Balance: ₦{users[phone]['airtime']:.2f}")

#                 dashboard(phone)

#             elif decision == '2':
#                 print("Transaction canceled")
#                 buy_air_data(phone)
        
#     elif choice == '2':
#         amount = float(input("Enter amount: ₦"))
#         recipient = input("Enter recipient phone number: ")

#         if amount <= 0:
#             print("\nAmount must be greater than zero!")
#             buy_air_data(phone)

#         elif amount > users[phone]['balance']:
#             print("\nInsufficient funds!")
#             buy_air_data(phone)
        
#         else:
#             print(f"\nSend ₦{amount:.2f} to {recipient}?")
#             decision = input("1. Confirm\n2. Cancel\n\nEnter choice: ")

#             if decision == '1': 
#                 users[phone]['balance'] -= amount
#                 if recipient == phone:
#                     users[phone]['airtime'] += amount
#                 transaction = {
#                     "type": "Airtime Purchase",
#                     "amount": amount,
#                     "recipient": recipient,
#                     "date": time.strftime("%Y-%m-%d %H:%M:%S")
#                 }
        
#                 users[phone]['transactions'].append(transaction)
#                 print(f"\nSuccess! ₦{amount:.2f} airtime purchased for {recipient}")
#                 if recipient == phone:
#                     print(f"New Airtime Balance: ₦{users[phone]['airtime']:.2f}")

#                 dashboard(phone)  

#             elif decision == '2':
#                 print("Transaction canceled")
#                 buy_air_data(phone) 

#     elif choice == '0':
#         print(f"\nThank you {phone} for using our service!")
#         dashboard(phone)
    
#     elif choice == '#':
#         exit()

#     else:
#         print('Invalid input\n')  
#         buy_air_data(phone)

#     dashboard(phone)


# def view_transaction(phone):
#     while True:
#         print(f"\n{'='*45}")
#         print(f"{'  TRANSACTION HISTORY  ':=^45}")
#         print(f"{'='*45}")
        
#         print('''\n
#     1. View All Transactions
#     2. View Airtime Transactions
#     3. View Data Transactions
#     0. Back to Menu
#     #. Exit
#     ''')
        
#         choice = input("\nEnter choice: ").strip()
        
#         if choice == '1':  # View All Transactions
#             if not users[phone]['transactions']:
#                 print("\nNo transactions found")
#             else:
#                 print("\n{:<25} {:<20} {:<15} {:<15}".format(
#                     "Date/Time", "Type", "Amount", "Recipient"))
#                 print("-" * 75)
                
#                 for trans in users[phone]['transactions']:
#                     amount = f"₦{trans.get('amount', 0):.2f}" if 'amount' in trans else f"{trans.get('data', 0):.2f}MB"
#                     print("{:<25} {:<20} {:<15} {:<15}".format(
#                         trans['date'],
#                         trans['type'],
#                         amount,
#                         trans.get('recipient', 'Self')
#                     ))
        
#         elif choice == '2':  # View Airtime Transactions
#             airtime_trans = [t for t in users[phone]['transactions'] if t['type'] in ['Send Airtime', 'Buy Airtime', 'Airtime Purchase']]
            
#             if not airtime_trans:
#                 print("\nNo airtime transactions found")
#             else:
#                 print("\n{:<25} {:<20} {:<15} {:<15}".format(
#                     "Date/Time", "Type", "Amount", "Recipient"))
#                 print("-" * 75)
                
#                 for trans in airtime_trans:
#                     print("{:<25} {:<20} ₦{:<14.2f} {:<15}".format(
#                         trans['date'],
#                         trans['type'],
#                         trans['amount'],
#                         trans.get('recipient', 'Self')
#                     ))
        
#         elif choice == '3':  # View Data Transactions
#             data_trans = [t for t in users[phone]['transactions'] if t['type'] in ['Send Data', 'Data Purchase']]
            
#             if not data_trans:
#                 print("\nNo data transactions found")
#             else:
#                 print("\n{:<25} {:<20} {:<15} {:<15}".format(
#                     "Date/Time", "Type", "Amount", "Recipient"))
#                 print("-" * 75)
                
#                 for trans in data_trans:
#                     print("{:<25} {:<20} {:<15}MB {:<15}".format(
#                         trans['date'],
#                         trans['type'],
#                         trans['data'],
#                         trans.get('recipient', 'Self')
#                     ))
        
#         elif choice == '0':
#             dashboard(phone)
        
#         elif choice == '#':
#             print(f"\nThank you {phone} for using our service!")
#             exit()
        
#         else:
#             print("\nInvalid choice! Please try again")

#         dashboard(phone)

# if __name__ == "__main__":
#     ussd_app()   

















# FIRST ATTEMPT - works but can make it better:
'''def home():
    print('\nWelcome to USSD App')
    ussd = input('USSD: ')

    while ussd != '*312#':
        user = input('Invalid ussd code!. \nPress enter to Try again or 1 to exit: ')
        if user == '1':
            exit()

        ussd = input('\nUSSD: ')
    
    dashboard()

def dashboard():
    print(f"\n\n{'='*45}")
    print(f"{'  Dashboard  ':=^45}")
    print(f"{'='*45}")
    
    print("""
    1. Data plan
    2. Enjoy 4.5GB for N1000
    3. Enjoy 7GB for N1500
    4. Business Plans
    5. XtraValue
    6. Roaming/Int'l
    99. Check Balance
    #. Exit
    """)

    # Data Plan 
    user = input('Choice: ').strip()
    if user == '1':
        print(f"\n\n{'='*45}")
        print(f"{'  Data Plan  ':=^45}")
        print(f"{'='*45}")

        print("""
    1. Daily plan
    2. Weekly plan
    3. Monthly plan
    0. Go to menu
    #. Exit
        """)

        # Daily Plan 
        user = input('Choice: ').strip()
        if user == '1':
            print(f"\n\n{'='*45}")
            print(f"{'  Daily plan  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. 100Mb for N100
    2. 1Gb for N300
    3. 3.2Gb for N1000
    0. Go to menu
    #. Exit
            """)
            
            # Daily Plan Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 100Mb for N100. Duration of 1 Day')  
            elif user == '2':
                print('You have successfully purchased 1Gb for N300. Duration of 1 Day')
            elif user == '3':
                print('You have successfully purchased 3.2Gb for N1000. Duration of 1 Day')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()     #recursive function            

        # Weekly Plan     
        elif user == '2':
            print(f"\n\n{'='*45}")
            print(f"{'  Weekly plan  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. 3.5Gb for N1500
    2. 8.5Gb for N3000
    3. 20Gb for N5000
    #. Exit
    0. Go to menu
            """)

            # Weekly Plan Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 3.5Gb for N1500. Duration of 1 Days')  
            elif user == '2':
                print('You have successfully purchased 8.5Gb for N3000. Duration of 1 Days')
            elif user == '3':
                print('You have successfully purchased 20Gb for N5000. Duration of 1 Days')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()    

        # Monthly Plan 
        elif user == '3':
            print(f"\n\n{'='*45}")
            print(f"{'  Monthly plan  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. 1.5Gb for N1500
    2. 5Gb for N3000
    3. 15Gb for N7000
    #. Exit
    0. Go to menu
            """)

            # Monthly Plan Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 1.5Gb for N1500. Duration of 30 Days')  
            elif user == '2':
                print('You have successfully purchased 5Gb for N3000. Duration of 30 Days')
            elif user == '3':
                print('You have successfully purchased 15Gb for N7000. Duration of 30 Days')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()            

        elif user == '0':
            dashboard()     

        elif user == '#':
            exit()

        else:
            print('Invalid input\n')
            dashboard()     #recursive function

    # 4.5Gb daily plan
    elif user == '2':
        print('You have successfully purchased 4.5Gb for N1000. Duration of 1 Day')

    # 7Gb daily plan
    elif user == '3':
        print('You have successfully purchased 7Gb for N1500. Duration of 1 Day')

    # Business Plan
    elif user == '4':
        print(f"\n\n{'='*45}")
        print(f"{'  Business Plan  ':=^45}")
        print(f"{'='*45}")

        print("""
    1. BizPlus Bundles & VAS
    2. Broadband Bundles
    3. Enterprise Wifi Bundles
    4. Data Coupon
    0. Go to menu
    #. Exit
        """)

        # BizPlus Bundles & VAS
        user = input('Choice: ').strip()
        if user == '1':
            print(f"\n\n{'='*45}")
            print(f"{'  BizPlus Bundles & VAS  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. Special Data Bundles
    2. Update BizPlus VAS Elements
    0. Go to menu
    #. Exit
            """)
            
            # BizPlus Bundles & VAS Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 1.4GMb for N600. Duration of 3 Day')  
            elif user == '2':
                print('You have successfully purchased 2.1Gb for N900. Duration of 7 Day')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()     #recursive function            

        # Broadband Bundles     
        elif user == '2':
            print(f"\n\n{'='*45}")
            print(f"{'  Broadband Bundles  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. Capped Plans
    2. Unlimited Plans
    3. Broadband Points Balance
    0. Go to menu
    #. Exit
            """)

            # Broadband Bundles Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 30Gb for N9000. Duration of 30 Days')  
            elif user == '2':
                print('You have successfully purchased Silver - Monthly FUP N30000. Duration of 30 Days')
            elif user == '3':
                print('You have successfully purchased Ruby - Monthly FUP N45000. Duration of 30 Days')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()    

        # Enterprise Wifi Bundles 
        elif user == '3':
            print(f"\n\n{'='*45}")
            print(f"{'  Enterprise Wifi Bundles  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. Basic Plan (Indoor)
    2. Advanced Plan (Indoor_512 users)
    3. Advanced Plan (Indoor_256 users)
    #. Exit
    0. Go to menu
            """)

            # Enterprise Wifi Bundles Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 500Gb for N58000. Duration of 30 Days')  
            elif user == '2':
                print('You have successfully purchased 500Gb for N61000. Duration of 30 Days')
            elif user == '3':
                print('You have successfully purchased 300Gb for N54000. Duration of 30 Days')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()            

        # Data Coupon
        elif user == '4':
            print(f"\n\n{'='*45}")
            print(f"{'  Data Coupon  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. Redeem Data Coupon
    2. Data Coupon Status
    0. Go to menu
    #. Exit
            """)

            # Data Coupon Choice
            user = input('Choice: ').strip()
            if user == '1':
                coupon = int(input('Enter Coupon Code: '))
                print(f'You have {coupon}% discount on purchase')  
            elif user == '2':
                coupon = int(input('Enter Coupon Code: '))
                if coupon <= 100:
                    print(f'Your {coupon}% discount coupon is active')
                else:
                    print('Invalid coupon\n')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()    

        elif user == '0':
            dashboard()     

        elif user == '#':
            exit()

        else:
            print('Invalid input\n')
            dashboard()     #recursive function

    # XtraValue Plan
    elif user == '5':
        print(f"\n\n{'='*45}")
        print(f"{'  XtraValue Plan  ':=^45}")
        print(f"{'='*45}")

        print("""
    1. XtraData
    2. XtraTalk
    3. Value Data
    0. Go to menu
    #. Exit
        """)

        # XtraData plan 
        user = input('Choice: ').strip()
        if user == '1':
            print(f"\n\n{'='*45}")
            print(f"{'  XtraData plan  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. XtraData 500
    2. XtraData 1500
    3. XtraData 3000
    0. Go to menu
    #. Exit
            """)
            
            # XtraData plan Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 7days 600MB +2mins +2 SMS')  
            elif user == '2':
                print('You have successfully purchased 30days 6GB +17mins +5 SMS') 
            elif user == '3':
                print('You have successfully received N8,500 & 1GB for 30days @N2,000')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()     #recursive function            

        # XtraTalk    
        elif user == '2':
            print(f"\n\n{'='*45}")
            print(f"{'  XtraTalk Plan  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. XtraTalk 500
    2. XtraTalk 1500
    3. XtraTalk 3000
    0. Go to menu
    #. Exit
            """)

            # XtraTalk Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 30days 300MB @N5,000')  
            elif user == '2':
                print('You have successfully purchased 30days 650MB @N10,000') 
            elif user == '3':
                print('You have successfully received N17,500 & 1GB for 30days @N3,500')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()    

        # Value Data 
        elif user == '3':
            print(f"\n\n{'='*45}")
            print(f"{'  Value Data Plan  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. 6.75GB at N3,000
    2. 14.5GB at N5,000
    0. Go to menu
    #. Exit
            """)

            # Value Data Plan Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 6.75GB at N3,000 for 30days')  
            elif user == '2':
                print('You have successfully purchased 14.5GB at N5,000 for 30days') 
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()            

        elif user == '0':
            dashboard()     

        elif user == '#':
            exit()

        else:
            print('Invalid input\n')
            dashboard()     

    # Roaming/Int'l
    elif user == '6':
        print(f"\n\n{'='*45}")
        print(f"{'  XtraValue Plan  ':=^45}")
        print(f"{'='*45}")

        print("""
    1. TravelPass plan
    2. Data Hybrid
    3. Premium Data Roaming
    0. Go to menu
    #. Exit
        """)

        # TravelPass plan 
        user = input('Choice: ').strip()
        if user == '1':
            print(f"\n\n{'='*45}")
            print(f"{'  TravelPass plan  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. Daily
    2. Weekly
    3. Monthly
    0. Go to menu
    #. Exit
            """)
            
            # TravelPass plan Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 1day(Voice+Data) 10mins/20SMS +250MB @N5,000')  
            elif user == '2':
                print('You have successfully purchased 7days(Voice) 50mins/100SMS +250MB @N10,000')
            elif user == '3':
                print('You have successfully purchased 30days 5GB Data @N40,000')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()     #recursive function            

        # Data Hybrid    
        elif user == '2':
            print(f"\n\n{'='*45}")
            print(f"{'  Data Hybrid  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. Eligible Bundle 
    2. Eligible Destinations
    #. Exit
    0. Go to menu
            """)

            # Data Hybrid Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('You have successfully purchased 7Gb for N3500. Duration of 1 Days')  
            elif user == '2':
                print('UAE(DU, Etisalat)')
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()    

        # Premium Data Roaming 
        elif user == '3':
            print(f"\n\n{'='*45}")
            print(f"{'  Premium Data Roaming  ':=^45}")
            print(f"{'='*45}")

            print("""
    1. Activate
    2. Deactivate
    0. Go to menu
    #. Exit
            """)

            # Premium Data Roaming Choice
            user = input('Choice: ').strip()
            if user == '1':
                print('Your Premium Data Roaming Data Plan as been activated')  
            elif user == '2':
                print('Your Premium Data Roaming Data Plan as been deactivated') 
            elif user == '0':
                dashboard()                  
            elif user == '#':
                exit()
            else:
                print('Invalid input\n')
                dashboard()            

        elif user == '0':
            dashboard()     

        elif user == '#':
            exit()

        else:
            print('Invalid input\n')
            dashboard()     

    # Next
    elif user == '99':
        next() 

    # Exit                     
    elif user == '#':
        exit()
    else:
        print('Invalid input\n')
        dashboard()     

home()
'''


