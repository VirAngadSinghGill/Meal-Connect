import streamlit as st
st.set_page_config(page_title="Meal Connect",page_icon="🥗",layout="wide")

# Store food details
if "donations" not in st.session_state:
    st.session_state.donations = []

if "requests" not in st.session_state:
    st.session_state.requests = []

if "page" not in st.session_state:
    st.session_state.page = "Home"


# Project title
st.title("🥗 Meal Connect")
st.subheader("No Food Wasted, No One Hungry!")
st.write("Share extra food with people who need it.")
st.info("Our mission is to reduce food waste and help hungry people.")

# Menu buttons
st.subheader("Choose an Option")
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    if st.button("🏠 Home"):
        st.session_state.page = "Home"

with col2:
    if st.button("🍱 Donate Food"):
        st.session_state.page = "Donate Food"

with col3:
    if st.button("🔍 Find Food"):
        st.session_state.page = "Find Food"

with col4:
    if st.button("📦 Requests"):
        st.session_state.page = "Food Requests"

with col5:
    if st.button("📊 Dashboard"):
        st.session_state.page = "Dashboard"

st.divider()


# Home page
if st.session_state.page == "Home":

    st.header("🏠 Welcome")

    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR332gCqMeFezVED1dmuRXMsnzTLsaVHoZmmSKaMRUIi60zcPMsDC_9-haL&s=10"
    )

    st.write("How does Meal Connect work?")
    st.write("1. People donate their extra food.")
    st.write("2. Volunteers find available food.")
    st.write("3. Volunteers request food.")
    st.write("4. Food reaches people in need.")
    st.success("Let's share food and spread happiness!")


# Donate food
elif st.session_state.page == "Donate Food":
    st.header("🍱 Donate Food")
    donor = st.text_input("Donor Name")
    food = st.text_input("Food Name")
    quantity = st.number_input("Number of Portions",min_value=1,max_value=10)
    location = st.text_input("Location")
    contact = st.text_input("Contact Number")
    time = st.text_input("Food Preparation Time")

    if st.button("Submit Donation"):
        if donor and food and location and contact and time:
            details = {
                "donor": donor,
                "food": food,
                "quantity": quantity,
                "location": location,
                "contact": contact,
                "time": time,
                "status": "Available"
            }

            st.session_state.donations.append(details)
            st.success("Thank you for donating food!")

        else:
            st.error("Please fill in all the details.")


# Find food
elif st.session_state.page == "Find Food":
    st.header("🔍 Available Food")
    if len(st.session_state.donations) == 0:
        st.warning("No food donations available.")
    else:
        for i, food in enumerate(st.session_state.donations):
            if food["status"] == "Available":
                st.subheader("🍛 " + food["food"])
                st.write("Donor:", food["donor"])
                st.write("Quantity:", food["quantity"], "portions")
                st.write("Location:", food["location"])
                st.write("Prepared Time:", food["time"])

                if st.button("Request Food", key=i):
                    request = {
                        "food": food["food"],
                        "donor": food["donor"],
                        "location": food["location"],
                        "donation_id": i,
                        "status": "Requested"
                    }

                    st.session_state.requests.append(request)
                    food["status"] = "Reserved"
                    st.success("Food requested successfully!")
                    st.rerun()

                st.divider()


# Food requests
elif st.session_state.page == "Food Requests":
    st.header("📦 Food Requests")
    if len(st.session_state.requests) == 0:
        st.warning("No requests available.")
    else:
        for i, request in enumerate(st.session_state.requests):
            st.subheader(request["food"])
            st.write("Donor:", request["donor"])
            st.write("Location:", request["location"])
            st.write("Status:", request["status"])
            if request["status"] == "Requested":
                if st.button("Mark as Collected", key="done" + str(i)):
                    request["status"] = "Collected"
                    st.session_state.donations[request["donation_id"]]["status"] = "Collected"
                    st.success("Food collected successfully!")
                    st.rerun()

            st.divider()


# Impact dashboard
elif st.session_state.page == "Dashboard":

    st.header("📊 Our Impact")
    total = len(st.session_state.donations)
    total_food = 0
    available = 0
    collected = 0
    for food in st.session_state.donations:
        total_food += food["quantity"]
        if food["status"] == "Available":
            available += food["quantity"]
        elif food["status"] == "Collected":
            collected += food["quantity"]
    col1, col2 = st.columns(2)
    col1.metric("Total Donations", total)
    col2.metric("Total Portions", total_food)
    col3, col4 = st.columns(2)
    col3.metric("Available Food", available)
    col4.metric("Collected Food", collected)
    st.write("Every small donation makes a big difference!")
    st.success("Together, we can help hungry people!")


# Footer
st.divider()
st.caption("Meal Connect | Made with ❤️ by Vir Angad Singh Gill")
st.caption("Share Food, Spread Happiness")

st.divider()
st.caption("Telephone Num | 07957436957")
st.caption("Email ID | hundalpreetigill@yahoo.co.in")