class user:
	def __init__(self, name, email, balance=0):
		self.name = name
		self.email = email
		self.balance = balance

	def display(self):
		print(f"Name: {self.name}, Email: {self.email}")

	def make_deposit(self, amount):
		self.balance += amount
		print(f"{self.name} has deposited {amount} dollars.")

	def make_withdrawal(self, amount):
		if self.balance >= amount:
			self.balance -= amount
			print(f"{self.name} has withdrawn {amount} dollars.")
		else:
			print(f"{self.name} does not have enough funds to withdraw {amount} dollars.")

	def display_user_balance(self):
		print(f"{self.name} has a balance of {self.balance} dollars.")
	
	def transfer(self, other_user, amount):
		self.make_withdrawal(amount)
		other_user.make_deposit(amount)

user1 = user("Alice", "alice@email.com")
user2 = user("Bob", "bob@email.com")
user3 = user("Charlie", "charlie@email.com")
user1.make_deposit(100)
user1.make_deposit(50)
user1.make_deposit(25)
user1.make_withdrawal(30)
user1.display_user_balance()

user2.make_deposit(200)
user2.make_deposit(100)
user2.make_withdrawal(50)
user2.make_withdrawal(25)
user2.display_user_balance()

user3.make_deposit(300)
user3.make_withdrawal(100)
user3.make_withdrawal(50)
user3.make_withdrawal(25)
user3.display_user_balance()
user1.transfer(user3, 50)
user1.display_user_balance()
user3.display_user_balance()