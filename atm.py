import streamlit as st
import json

def load_balance():
    with open(mybalance, 'r') as f:
        return json.load(f)["balance"]

mybalance = "mybalance.json"
def save_balance(balance):
    with open(mybalance, "w")as f:
        json.dump({"balance": balance}, f)

class ATM:

    def __init__(self):
        self.balance = load_balance()

    def __str__(self):
        return f"The Current Balance for {self.owner} is {self.balance} amount."

    def deposit(self, amount):
        # self.amount = amount
        self.balance += amount
        save_balance(self.balance)
        st.success("Thank you, Deposit Success")

    def withdrawal(self, amount):
        # self.amount = amount
        if self.balance >= amount:
            self.balance -= amount
            save_balance(self.balance)
            st.success("Thank you, Withdrawal Success")
        else:
            st.error(f"Insuficiant Balance, Current Balance: {self.balance}")

    def get_balance(self):
        return self.balance


myatm = ATM()
st.title("Welcome to ATM Machine")

actions = st.selectbox("Choose your action", ["Deposit","Withdrawal", "Balance"])

if actions == "Deposit":
    amount = st.number_input("Enter your deposit amount", step=10)
    if st.button("Deposit"):
        myatm.deposit(amount)

if actions == "Withdrawal":
    amount = st.number_input("Enter your withdrawal amount", step=10)
    if st.button("Withdrawal"):
        myatm.withdrawal(amount)

else:
    st.info(f"Current Balance is {myatm.get_balance()}")