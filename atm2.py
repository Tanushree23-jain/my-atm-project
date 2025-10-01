import streamlit as st

# Initialize session state
if "balance" not in st.session_state:
    st.session_state.balance = 0
if "user_name" not in st.session_state:
    st.session_state.user_name = None
if "pin" not in st.session_state:
    st.session_state.pin = None
if "verified" not in st.session_state:
    st.session_state.verified = False
if "menu" not in st.session_state:
    st.session_state.menu = False


def create_username():
    st.subheader("AADHAR : VERIFIED ✅")
    st.subheader("PAN CARD : VERIFIED ✅")
    st.write("YOU CAN REGISTER YOUR NAME AND SET A PIN:")

    user_name = st.text_input("USER NAME:")
    pin = st.text_input("SET A 4-DIGIT PIN:", type="password")

    if st.button("Register"):
        if pin.isdigit() and len(pin) == 4:
            st.session_state.user_name = user_name
            st.session_state.pin = pin
            st.success(f"Hi, {user_name}. You are registered successfully 🎉")
        else:
            st.error("PIN must be 4 digits.")


def verify_pin():
    st.write("Enter your PIN to continue services:")

    pin2 = st.text_input("VERIFY YOUR PIN:", type="password")
    if st.button("Verify"):
        if pin2 == st.session_state.pin:
            st.session_state.verified = True
            st.success("VERIFIED ✅. THANK YOU FOR THE CO-OPERATION 😊")
        else:
            st.error("❌ INVALID PIN. Try again.")


def menu():
    st.subheader("What services do you want?")
    option = st.radio("Choose an option:", [
                      "Withdraw", "Deposit", "Check Balance", "Exit"])

    if option == "Withdraw":
        debit = st.number_input(
            "Enter the amount to withdraw:", min_value=0, step=1)
        if st.button("Withdraw"):
            if debit <= st.session_state.balance:
                st.session_state.balance -= debit
                st.success(
                    f"Amount withdrawn. Balance left: {st.session_state.balance}")
            else:
                st.error("INSUFFICIENT BALANCE !!")

    elif option == "Deposit":
        credit = st.number_input(
            "Enter the amount to deposit:", min_value=0, step=1)
        if st.button("Deposit"):
            st.session_state.balance += credit
            st.success(
                f"Amount deposited. Balance left: {st.session_state.balance}")

    elif option == "Check Balance":
        if st.button("Show Balance"):
            st.info(f"The current balance is: {st.session_state.balance}")

    elif option == "Exit":
        st.warning("Thank you for using ATB Bank services 🙏")
        st.session_state.menu = False


def main():
    st.title("🏦 ATB BANKING SERVICES")

    if st.session_state.user_name is None:
        create_username()

    elif not st.session_state.verified:
        verify_pin()

    else:
        menu()


if __name__ == "__main__":
    main()
