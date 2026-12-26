import streamlit as st
import pandas as pd
import plotly.express as px

# Premium Dark Chart Theme

px.defaults.template = "plotly_dark"

px.defaults.color_discrete_sequence = [
    "#34D399",
    "#60A5FA",
    "#A78BFA",
    "#FBBF24",
    "#F87171",
    "#22D3EE",
    "#F472B6"
]

# PREMIUM DARK THEME

st.markdown("""
<style>
    [data-testid="stForm"] {
    background-color: #111C2E;
    padding: 25px;
    border: 1px solid #26364D;
    border-radius: 14px;
    margin-bottom: 20px;
    }

    [data-testid="stForm"] label {
        color: #E2E8F0;
        font-weight: 500;
    }

    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stDateInput"] input,
    [data-testid="stSelectbox"] div[data-baseweb="select"] {
        background-color: #1E293B;
        border-radius: 8px;
    }

    [data-testid="stTextInput"] input:focus,
    [data-testid="stNumberInput"] input:focus {
        border-color: #34D399;
        box-shadow: 0 0 0 1px #34D399;
    }

    /* Main Background */
    .stApp {
        background-color: #0B1120;
        color: #F8FAFC;
    }

    /* Main Content */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #111827;
        border-right: 1px solid #263244;
    }

    /* Sidebar Text */
    [data-testid="stSidebar"] * {
        color: #E2E8F0;
    }

    /* Headings */
    h1, h2, h3 {
        color: #F8FAFC !important;
        font-weight: 700;
    }

    /* Normal Text */
    p, label {
        color: #CBD5E1;
    }

    /* Metric Cards */
    [data-testid="stMetric"] {
        background-color: #172235;
        border: 1px solid #26364D;
        padding: 20px;
        border-radius: 14px;
    }

    [data-testid="stMetricValue"] {
        color: #34D399;
    }

    /* Buttons */
    .stButton > button,
    .stDownloadButton > button {
        background-color: #059669;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background-color: #047857;
        color: white;
        border: none;
    }

    /* Input Fields */
    input, textarea {
        background-color: #1E293B !important;
        color: white !important;
    }

    /* Data Tables */
    
    [data-testid="stDataFrame"] {
    border: 1px solid #26364D;
    border-radius: 14px;
    overflow: hidden;
    background-color: #111C2E;
    }

    [data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #059669, #10B981);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
    transition: 0.3s ease;
    }

    [data-testid="stFormSubmitButton"] button:hover {
        background: linear-gradient(90deg, #047857, #059669);
        transform: translateY(-2px);
    }

    [data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label {
        background-color: #172235;
        padding: 10px 12px;
        border-radius: 8px;
        transition: 0.2s ease;
    }

    [data-testid="stSidebar"] [role="radiogroup"] label:hover {
        background-color: #26364D;
    }

    [data-testid="stAlert"] {
    border-radius: 12px;
    border: 1px solid #26364D;
    padding: 12px;
    margin-bottom: 15px;
    }

    [data-testid="stAlert"] p {
    color: #064E3B !important;
    font-weight: 700 !important;
    }

    [data-testid="stMetric"] {
    transition: all 0.25s ease;
    }

    [data-testid="stMetric"]:hover {
        border-color: #34D399;
        transform: translateY(-3px);
        box-shadow: 0 5px 18px rgba(52, 211, 153, 0.12);
    }

    @media (max-width: 768px) {

    .stMarkdown {
    max-width: 100%;
    overflow-wrap: break-word;
    }

    h2, h3 {
        line-height: 1.4 !important;
        white-space: normal !important;
        overflow-wrap: break-word !important;
    }

    .block-container {
        padding-top: 1.5rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }

    /* Compact Dashboard on Mobile */
    @media (max-width: 768px) {

    .block-container {
        padding-top: 0.8rem;
        padding-bottom: 1rem;
    }

    h2 {
        font-size: 21px !important;
        margin-bottom: 5px !important;
    }

    [data-testid="stCaptionContainer"] {
        margin-bottom: 5px;
    }

    [data-testid="stNumberInput"] {
        margin-bottom: 5px;
    }

    [data-testid="stAlert"] {
        padding: 8px;
        margin-top: 8px;
    }

    [data-testid="stMetric"] {
        padding: 10px;
        margin-bottom: 5px;
    }
    }

    [data-testid="stPlotlyChart"] {
    width: 100%;
    overflow: hidden;
    }

    [data-testid="stPlotlyChart"] iframe {
        max-width: 100%;
    }

    [data-testid="stMetric"] {
    padding: 12px;
    margin-bottom: 8px;
    }

    [data-testid="stMetricValue"] {
        font-size: 24px;
    }
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    [data-testid="stForm"] {
        padding: 15px;
    }

    h1 {
        font-size: 26px !important;
    }

    h2 {
        font-size: 22px !important;
    }
    }

    [data-testid="stHeader"] {
    background-color: #0B1120;
    }

    [data-testid="stToolbar"] {
        background-color: transparent;
    }

</style>
""", unsafe_allow_html=True)
from database.db import create_table, add_expense, get_expenses, update_expense, delete_expense
from datetime import date

# Create database table
create_table()



with st.sidebar:
    st.markdown("## FinTrack")
    st.caption("PERSONAL FINANCE MANAGER")
    st.divider()

    page = st.radio(
        "Navigation",
        ["Dashboard", "Add Expense", "View Expenses", "Edit Expense", "Delete Expense"]
    )
    st.divider()
    st.caption("FinTrack v1.0")
    st.caption("Personal Finance Manager")



if page == "Add Expense":
    st.markdown("## Record a New Expense")
    st.caption("Keep track of where your money goes.")

    st.subheader("Add a New Expense")
    with st.form("expense_form"):

        amount = st.number_input(
            "Enter Amount (₹)",
            min_value=0.01,
            step=1.0
        )

        category = st.selectbox(
            "Select Category",
            [
                "Food",
                "Travel",
                "Shopping",
                "Education",
                "Bills",
                "Entertainment",
                "Other"
            ]
        )

        description = st.text_input("Enter Description")

        expense_date = st.date_input("Select Date", date.today())

        submit = st.form_submit_button("Add Expense")

    if submit:
        add_expense(
            amount,
            category,
            description,
            expense_date.strftime("%Y-%m-%d")
        )
        st.success("Expense added successfully!")

if page == "Dashboard":

    st.markdown("""
    <div style="padding: 10px 0 25px 0;">
        <h1 style="font-size: 38px; margin-bottom: 5px;">
            Personal Finance Dashboard
        </h1>
        <p style="color: #94A3B8; font-size: 16px;">
            Track your money. Manage your budget. Build better financial habits.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Financial Overview")
    st.caption("Your personal spending at a glance")

    
    st.subheader("Expense Summary")

    # Monthly Budget
    monthly_budget = st.number_input(
        "Set Your Monthly Budget (₹)",
        min_value=100.0,
        value=10000.0,
        step=500.0
    )

    expenses = get_expenses()

    if expenses:

        # Convert expenses into DataFrame
        df = pd.DataFrame(
            expenses,
            columns=[
                "ID",
                "Amount",
                "Category",
                "Description",
                "Date"
            ]
        )

        # Calculate total expenses
        total_amount = df["Amount"].sum()

        # Calculate monthly expenses
        df["Date"] = pd.to_datetime(df["Date"])

        current_month = pd.Timestamp.today().to_period("M")

        monthly_expenses = df[
            df["Date"].dt.to_period("M") == current_month
        ]

        monthly_total = monthly_expenses["Amount"].sum()

        # Calculate transactions and average
        total_transactions = len(df)

        average_expense = total_amount / total_transactions

        # Calculate remaining budget
        remaining_budget = monthly_budget - monthly_total

        # First Row - Main Metrics
        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Expenses",
            f"₹{total_amount:.2f}"
        )

        col2.metric(
            "Total Transactions",
            total_transactions
        )

        col3.metric(
            "Average Expense",
            f"₹{average_expense:.2f}"
        )

        st.write("")

        # Second Row - Monthly Metrics
        col4, col5 = st.columns(2)

        col4.metric(
            "Current Month Spending",
            f"₹{monthly_total:.2f}"
        )

        if remaining_budget >= 0:
            col5.metric(
                "Remaining Budget",
                f"₹{remaining_budget:.2f}"
            )
        else:
            col5.metric(
                "Budget Exceeded By",
                f"₹{abs(remaining_budget):.2f}"
            )

        # Budget Alert
        if monthly_total > monthly_budget:
            st.warning(" Warning! You have exceeded your monthly budget.")
        else:
            st.success(" You are within your monthly budget!")

    else:
        st.info("No expenses found. Start by adding your first expense!")

if page == "View Expenses":

    st.markdown("##  Expense Transactions")
    st.caption("Review, filter and analyse your spending history.")

    expenses = get_expenses()

    if expenses:

        df = pd.DataFrame(
            expenses,
            columns=[
                "ID",
                "Amount",
                "Category",
                "Description",
                "Date"
            ]
        )

        # Expense Filters
        with st.expander("🔍 Filter Expenses", expanded=True):

            col1, col2 = st.columns(2)

            with col1:
                selected_category = st.selectbox(
                    "Choose Category",
                    ["All"] + list(df["Category"].unique()),
                    key="category_filter"
                )

            with col2:
                selected_date = st.date_input(
                    "Choose Expense Date",
                    date.today()
                )

        # Apply Category Filter
        if selected_category == "All":
            filtered_df = df.copy()
        else:
            filtered_df = df[
                df["Category"] == selected_category
            ].copy()

        # Apply Date Filter
        filtered_df = filtered_df[
            filtered_df["Date"] == selected_date.strftime("%Y-%m-%d")
        ]

        # Filtered Transactions
        st.subheader("Filtered Transactions")

        st.dataframe(
            filtered_df,
            width="stretch",
            hide_index=True,
            column_config={
                "ID": st.column_config.NumberColumn("ID"),
                "Amount": st.column_config.NumberColumn(
                    "Amount",
                    format="₹%.2f"
                )
            }
        )

        # CSV Download
        csv_data = filtered_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Expenses as CSV",
            data=csv_data,
            file_name="expenses.csv",
            mime="text/csv"
        )

        # Monthly Summary
        df["Date"] = pd.to_datetime(df["Date"])
        df["Month"] = df["Date"].dt.strftime("%B %Y")

        monthly_totals = (
            df.groupby("Month")["Amount"]
            .sum()
            .reset_index()
        )

        with st.expander(" Monthly Expense Summary"):

            st.dataframe(
                monthly_totals,
                width="stretch",
                hide_index=True
            )

        # Category Summary
        category_totals = (
            df.groupby("Category")["Amount"]
            .sum()
            .reset_index()
        )

        with st.expander(" Category-wise Expense Summary"):

            st.dataframe(
                category_totals,
                width="stretch",
                hide_index=True
            )

        # Charts
        st.subheader("Spending Analytics")

        tab1, tab2 = st.tabs([
            " Pie Chart",
            " Bar Chart"
        ])

        with tab1:

            fig = px.pie(
                category_totals,
                names="Category",
                values="Amount",
                title="Expense Distribution",
                hole=0.55
            )

            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#0B1120",
                plot_bgcolor="#0B1120",
                font_color="#CBD5E1",
                height=320,
                margin=dict(l=10, r=10, t=55, b=10)
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        with tab2:

            bar_fig = px.bar(
                category_totals,
                x="Category",
                y="Amount",
                title="Category-wise Spending",
                text_auto=".2f",
                color="Amount",
                color_continuous_scale=["#1E293B", "#34D399"]
            )

            bar_fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#0B1120",
                plot_bgcolor="#0B1120",
                font_color="#CBD5E1",
                height=320,
                margin=dict(l=10, r=10, t=55, b=10)
            )

            st.plotly_chart(
                bar_fig,
                width="stretch"
            )

    else:
        st.info("No expenses found.")

if page == "Edit Expense":
    st.markdown("##  Update Expense")
    st.caption("Modify your existing expense records.")

    st.subheader("Edit Expense")

    expenses = get_expenses()

    if expenses:

        expense_options = {
            f"ID: {expense[0]} - {expense[3]} (₹{expense[1]})": expense
            for expense in expenses
        }

        selected_expense = st.selectbox(
            "Select Expense to Edit",
            list(expense_options.keys()),
            key="edit_expense"
        )

        expense = expense_options[selected_expense]

        with st.form("edit_expense_form"):

            new_amount = st.number_input(
                "Amount",
                min_value=0.01,
                value=float(expense[1]),
                key="edit_amount"
            )

            new_category = st.selectbox(
                "Category",
                ["Food", "Travel", "Shopping", "Education",
                 "Bills", "Entertainment", "Other"],
                index=[
                    "Food", "Travel", "Shopping", "Education",
                    "Bills", "Entertainment", "Other"
                ].index(expense[2]),
                key="edit_category"
            )

            new_description = st.text_input(
                "Description",
                value=expense[3] or "",
                key="edit_description"
            )

            new_date = st.date_input(
                "Date",
                value=pd.to_datetime(expense[4]).date(),
                key="edit_date"
            )

            update_button = st.form_submit_button("Update Expense")

        if update_button:

            update_expense(
                expense[0],
                new_amount,
                new_category,
                new_description,
                new_date.strftime("%Y-%m-%d")
            )

            st.success("Expense updated successfully!")

            st.rerun()

    else:
        st.info("No expenses available to edit.")

if page == "Delete Expense":
    st.markdown("## Manage Expense Removal")
    st.caption("Remove expense records you no longer need.")

    st.subheader("Delete Expense")

    expenses = get_expenses()

    if expenses:

        expense_options = {
            f"ID: {expense[0]} - {expense[3]} (₹{expense[1]})": expense[0]
            for expense in expenses
        }

        selected_expense = st.selectbox(
            "Select Expense to Delete",
            list(expense_options.keys()),
            key="delete_expense"
        )

        if st.button("Delete Expense"):

            delete_expense(expense_options[selected_expense])

            st.success("Expense deleted successfully!")

            st.rerun()

    else:
        st.info("No expenses available to delete.")