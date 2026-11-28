import tkinter as tk
from tkinter import scrolledtext
import sqlite3


# =========================================================
# DATABASE FUNCTIONS
# =========================================================

def get_financial_data():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE LOWER(type) = 'income'
    """)

    income = cursor.fetchone()[0]

    if income is None:
        income = 0

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE LOWER(type) = 'expense'
    """)

    expense = cursor.fetchone()[0]

    if expense is None:
        expense = 0

    balance = income - expense

    conn.close()

    return income, expense, balance


def get_biggest_expense():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, amount
        FROM expenses
        WHERE LOWER(type) = 'expense'
        ORDER BY amount DESC
        LIMIT 1
    """)

    result = cursor.fetchone()

    conn.close()

    return result


def get_category_expense(category):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(amount)
        FROM expenses
        WHERE LOWER(type) = 'expense'
        AND LOWER(category) = ?
    """, (category.lower(),))

    result = cursor.fetchone()[0]

    conn.close()

    if result is None:
        result = 0

    return result


def get_spending_by_category():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        WHERE LOWER(type) = 'expense'
        GROUP BY category
        ORDER BY SUM(amount) DESC
    """)

    results = cursor.fetchall()

    conn.close()

    return results


# =========================================================
# FINANCIAL HEALTH SCORE
# =========================================================

def get_financial_health():

    income, expense, balance = get_financial_data()

    if income <= 0:

        return (
            0,
            "No Data",
            "Please add your income and expenses first."
        )

    savings_percentage = (balance / income) * 100

    score = 0

    # Savings Score
    if savings_percentage >= 30:
        score += 40

    elif savings_percentage >= 20:
        score += 35

    elif savings_percentage >= 10:
        score += 25

    elif savings_percentage > 0:
        score += 15

    # Expense Control Score
    expense_percentage = (expense / income) * 100

    if expense_percentage <= 50:
        score += 30

    elif expense_percentage <= 70:
        score += 25

    elif expense_percentage <= 90:
        score += 15

    elif expense_percentage <= 100:
        score += 5

    # Balance Score
    if balance > 0:
        score += 20

    elif balance == 0:
        score += 10

    # Consistency Bonus
    if savings_percentage >= 20:
        score += 10

    elif savings_percentage > 0:
        score += 5

    if score > 100:
        score = 100

    # Health Category
    if score >= 80:

        health = "Excellent 🟢"

        advice = (
            "Your financial health is excellent.\n"
            "You are controlling your expenses and "
            "maintaining good savings."
        )

    elif score >= 60:

        health = "Good 🟢"

        advice = (
            "Your financial health is good.\n"
            "Keep controlling unnecessary expenses "
            "and try to increase your savings."
        )

    elif score >= 40:

        health = "Average 🟡"

        advice = (
            "Your financial health is average.\n"
            "Try reducing unnecessary spending and "
            "increase your monthly savings."
        )

    elif score >= 20:

        health = "Needs Improvement 🟠"

        advice = (
            "Your finances need improvement.\n"
            "Focus on reducing expenses and creating "
            "a proper monthly budget."
        )

    else:

        health = "Poor 🔴"

        advice = (
            "Your financial health needs serious attention.\n"
            "Your expenses are very high compared to "
            "your income. Create a strict budget."
        )

    return score, health, advice


# =========================================================
# AI SPENDING PATTERN ANALYSIS
# =========================================================

def get_spending_analysis():

    income, expense, balance = get_financial_data()

    if income <= 0 and expense <= 0:

        return (
            "📊 AI Spending Analysis\n\n"
            "I don't have enough transaction data yet.\n\n"
            "Please add some income and expense records first."
        )

    if income > 0:
        expense_percentage = (expense / income) * 100
    else:
        expense_percentage = 100

    results = get_spending_by_category()

    response = "🤖 AI SPENDING ANALYSIS\n\n"

    response += f"💰 Total Income: ₹{income:,.2f}\n"
    response += f"💸 Total Expenses: ₹{expense:,.2f}\n"
    response += f"💵 Balance: ₹{balance:,.2f}\n\n"

    response += (
        f"📊 You are using approximately "
        f"{expense_percentage:.1f}% of your income.\n\n"
    )

    if expense_percentage <= 50:

        response += (
            "🟢 Spending Level: Excellent\n"
            "Your expenses are well controlled.\n\n"
        )

    elif expense_percentage <= 70:

        response += (
            "🟢 Spending Level: Good\n"
            "Your spending is reasonable, but you can "
            "still improve your savings.\n\n"
        )

    elif expense_percentage <= 90:

        response += (
            "🟡 Spending Level: Moderate\n"
            "A large portion of your income is being spent.\n\n"
        )

    elif expense_percentage <= 100:

        response += (
            "🟠 Spending Level: High\n"
            "Your expenses are very close to your income.\n\n"
        )

    else:

        response += (
            "🔴 Spending Level: Very High\n"
            "Your expenses are higher than your income.\n\n"
        )

    if results:

        response += "📂 Spending by Category:\n\n"

        for category, amount in results:

            response += (
                f"• {category}: ₹{amount:,.2f}\n"
            )

        response += "\n"

        highest_category = results[0][0]
        highest_amount = results[0][1]

        response += (
            f"⚠️ Highest Spending Category:\n"
            f"{highest_category} - ₹{highest_amount:,.2f}\n\n"
        )

        if income > 0:

            category_percentage = (
                highest_amount / income
            ) * 100

            response += (
                f"That category uses approximately "
                f"{category_percentage:.1f}% of your income.\n\n"
            )

    response += "💡 AI Recommendation:\n\n"

    if balance < 0:

        response += (
            "Your expenses are higher than your income. "
            "Focus on reducing unnecessary spending immediately."
        )

    elif expense_percentage > 80:

        response += (
            "Your spending is quite high. "
            "Try reducing your highest spending category "
            "and increase your savings."
        )

    elif expense_percentage > 60:

        response += (
            "Your spending is manageable, but you can "
            "improve your financial position by cutting "
            "unnecessary expenses."
        )

    else:

        response += (
            "Your spending is under control. "
            "Keep tracking your expenses and continue "
            "building your savings."
        )

    return response


# =========================================================
# AI RESPONSE FUNCTION
# =========================================================

def get_response(user):

    user = user.lower().strip()

    income, expense, balance = get_financial_data()

    # -----------------------------------------------------
    # GREETING
    # -----------------------------------------------------

    if user in ["hi", "hello", "hey", "hii", "helo"]:

        return (
            "Hello! 👋\n\n"
            "I'm your AI Financial Assistant.\n\n"
            "You can ask me:\n"
            "• What is my total income?\n"
            "• How much did I spend?\n"
            "• What is my balance?\n"
            "• What is my biggest expense?\n"
            "• Where do I spend the most?\n"
            "• Analyze my spending\n"
            "• What is my financial health score?\n"
            "• How can I save money?\n"
            "• Give me a budget"
        )

    # -----------------------------------------------------
    # SPENDING ANALYSIS
    # -----------------------------------------------------

    elif (
        "analyze my spending" in user
        or "analyze my expenses" in user
        or "spending analysis" in user
        or "spending pattern" in user
        or "spending habits" in user
        or "analyze spending" in user
        or "where am i spending too much" in user
    ):

        return get_spending_analysis()

    # -----------------------------------------------------
    # FINANCIAL HEALTH
    # -----------------------------------------------------

    elif (
        "financial health" in user
        or "health score" in user
        or "financial score" in user
        or "money health" in user
        or "financial condition" in user
        or "how healthy are my finances" in user
    ):

        score, health, advice = get_financial_health()

        if income <= 0 and expense <= 0:

            return (
                "📊 Financial Health Score\n\n"
                "I don't have enough data yet.\n\n"
                "Please add your income and expenses first."
            )

        return (
            "📊 YOUR FINANCIAL HEALTH\n\n"
            f"⭐ Score: {score}/100\n\n"
            f"Status: {health}\n\n"
            f"{advice}\n\n"
            f"💰 Income: ₹{income:,.2f}\n"
            f"💸 Expenses: ₹{expense:,.2f}\n"
            f"💵 Balance: ₹{balance:,.2f}\n\n"
            "This score is an educational indicator "
            "based on your recorded income, expenses "
            "and savings."
        )

    # -----------------------------------------------------
    # TOTAL INCOME
    # -----------------------------------------------------

    elif (
        "total income" in user
        or "my income" in user
        or user == "income"
        or "how much income" in user
    ):

        return (
            "💰 Your Total Income\n\n"
            f"₹{income:,.2f}\n\n"
            "This amount is calculated from your "
            "income records in the database."
        )

    # -----------------------------------------------------
    # TOTAL EXPENSE
    # -----------------------------------------------------

    elif (
        "total expense" in user
        or "total expenses" in user
        or "how much did i spend" in user
        or "my expenses" in user
        or "my expense" in user
        or "how much expense" in user
        or user == "expense"
        or user == "expenses"
    ):

        return (
            "💸 Your Total Expenses\n\n"
            f"₹{expense:,.2f}\n\n"
            "This amount is calculated from your "
            "expense records in the database."
        )

    # -----------------------------------------------------
    # BALANCE
    # -----------------------------------------------------

    elif (
        "balance" in user
        or "remaining money" in user
        or "money left" in user
        or "how much money do i have" in user
    ):

        if balance > 0:

            return (
                "💰 Your Current Balance\n\n"
                f"₹{balance:,.2f}\n\n"
                "Great! Your income is higher than "
                "your expenses. 👍"
            )

        elif balance == 0:

            return (
                "💰 Your Current Balance\n\n"
                "₹0.00\n\n"
                "Your income and expenses are equal."
            )

        else:

            return (
                "⚠️ Your Current Balance\n\n"
                f"₹{balance:,.2f}\n\n"
                "Your expenses are higher than your income."
            )

    # -----------------------------------------------------
    # BIGGEST EXPENSE
    # -----------------------------------------------------

    elif (
        "biggest expense" in user
        or "largest expense" in user
        or "highest expense" in user
        or "most expensive" in user
    ):

        result = get_biggest_expense()

        if result:

            category = result[0]
            amount = result[1]

            return (
                "🔴 Your Biggest Expense\n\n"
                f"Category: {category}\n"
                f"Amount: ₹{amount:,.2f}\n\n"
                "This is your highest single expense."
            )

        else:

            return "You don't have any expense records yet."

    # -----------------------------------------------------
    # WHERE DO I SPEND THE MOST
    # -----------------------------------------------------

    elif (
        "where do i spend the most" in user
        or "where i spend the most" in user
        or "spend the most" in user
        or "highest spending category" in user
    ):

        results = get_spending_by_category()

        if not results:

            return "You don't have any expense records yet."

        response = "📊 Your Spending Analysis\n\n"

        for category, amount in results:

            response += (
                f"• {category}: ₹{amount:,.2f}\n"
            )

        response += (
            "\n💡 Your highest spending category is "
            f"'{results[0][0]}' with "
            f"₹{results[0][1]:,.2f}."
        )

        return response

    # -----------------------------------------------------
    # FOOD
    # -----------------------------------------------------

    elif "food" in user:

        amount = get_category_expense("food")

        return (
            "🍔 Food Spending\n\n"
            f"You have spent ₹{amount:,.2f} on food.\n\n"
            "💡 Tip: Try reducing food delivery and "
            "eating out to save more money."
        )

    # -----------------------------------------------------
    # SHOPPING
    # -----------------------------------------------------

    elif "shopping" in user:

        amount = get_category_expense("shopping")

        return (
            "🛍️ Shopping Spending\n\n"
            f"You have spent ₹{amount:,.2f} on shopping.\n\n"
            "💡 Tip: Wait before making unnecessary "
            "purchases and compare prices."
        )

    # -----------------------------------------------------
    # TRAVEL
    # -----------------------------------------------------

    elif "travel" in user:

        amount = get_category_expense("travel")

        return (
            "✈️ Travel Spending\n\n"
            f"You have spent ₹{amount:,.2f} on travel.\n\n"
            "💡 Tip: Book tickets early and compare "
            "different travel options."
        )

    # -----------------------------------------------------
    # RENT
    # -----------------------------------------------------

    elif "rent" in user:

        amount = get_category_expense("rent")

        return (
            "🏠 Rent Spending\n\n"
            f"You have spent ₹{amount:,.2f} on rent."
        )

    # -----------------------------------------------------
    # SAVING ADVICE
    # -----------------------------------------------------

    elif (
        "save money" in user
        or "saving" in user
        or "how can i save" in user
        or "how to save" in user
    ):

        if income > 0:

            saving_percentage = (balance / income) * 100

            return (
                "💡 AI Saving Advice\n\n"
                f"Income: ₹{income:,.2f}\n"
                f"Expenses: ₹{expense:,.2f}\n"
                f"Balance: ₹{balance:,.2f}\n\n"
                f"You are currently saving approximately "
                f"{saving_percentage:.1f}% of your income.\n\n"
                "Tips:\n"
                "• Track every expense\n"
                "• Reduce unnecessary shopping\n"
                "• Control food delivery expenses\n"
                "• Set a monthly saving target\n"
                "• Try to save at least 20% of your income"
            )

        else:

            return (
                "💡 Start recording your income and "
                "expenses so I can give you saving advice."
            )

    # -----------------------------------------------------
    # BUDGET
    # -----------------------------------------------------

    elif (
        "budget" in user
        or "50 30 20" in user
        or "50-30-20" in user
    ):

        if income > 0:

            needs = income * 0.50
            wants = income * 0.30
            savings = income * 0.20

            return (
                "📊 Recommended Monthly Budget\n\n"
                f"Your Income: ₹{income:,.2f}\n\n"
                f"50% Needs: ₹{needs:,.2f}\n"
                f"30% Wants: ₹{wants:,.2f}\n"
                f"20% Savings: ₹{savings:,.2f}\n\n"
                "This is based on the popular "
                "50-30-20 budgeting rule."
            )

        else:

            return (
                "Please add your income first so I can "
                "calculate your personalized budget."
            )

    # -----------------------------------------------------
    # INVESTMENT
    # -----------------------------------------------------

    elif "investment" in user or "invest" in user:

        return (
            "📈 Investment Suggestions\n\n"
            "For general financial planning, common "
            "options people consider include:\n\n"
            "• SIP / Mutual Funds\n"
            "• Fixed Deposits\n"
            "• Emergency Fund\n"
            "• Recurring Deposits\n\n"
            "Always understand the risk before investing."
        )

    # -----------------------------------------------------
    # DEBT
    # -----------------------------------------------------

    elif (
        "debt" in user
        or "loan" in user
        or "emi" in user
    ):

        return (
            "⚠️ Debt Management Tips\n\n"
            "• Pay high-interest debt first\n"
            "• Pay EMIs on time\n"
            "• Avoid unnecessary loans\n"
            "• Keep an emergency fund\n"
            "• Don't borrow more than you can repay"
        )

    # -----------------------------------------------------
    # THANKS
    # -----------------------------------------------------

    elif (
        "thanks" in user
        or "thank you" in user
        or user == "thank"
    ):

        return (
            "You're welcome! 😊\n\n"
            "I'm always here to help with your finances."
        )

    # -----------------------------------------------------
    # HELP
    # -----------------------------------------------------

    elif (
        "help" in user
        or "what can you do" in user
        or "commands" in user
    ):

        return (
            "🤖 I can help you with:\n\n"
            "💰 Income\n"
            "💸 Expenses\n"
            "📊 Spending Analysis\n"
            "🔴 Biggest Expense\n"
            "💵 Balance\n"
            "📊 Financial Health Score\n"
            "🍔 Food Spending\n"
            "🛍️ Shopping Spending\n"
            "✈️ Travel Spending\n"
            "💡 Saving Advice\n"
            "📋 Budget Planning\n"
            "📈 Investment Tips\n"
            "⚠️ Debt Management"
        )

    # -----------------------------------------------------
    # UNKNOWN
    # -----------------------------------------------------

    else:

        return (
            "Sorry! 😕 I don't understand that yet.\n\n"
            "Try asking:\n\n"
            "• What is my total income?\n"
            "• How much did I spend?\n"
            "• What is my balance?\n"
            "• What is my biggest expense?\n"
            "• Where do I spend the most?\n"
            "• Analyze my spending\n"
            "• What is my financial health score?\n"
            "• How can I save money?\n"
            "• Give me a budget\n"
            "• Help"
        )


# =========================================================
# CHATBOT WINDOW
# =========================================================

def open_chatbot():

    window = tk.Toplevel()

    window.title("AI Financial Chatbot")
    window.geometry("900x650")
    window.configure(bg="white")

    title = tk.Label(
        window,
        text="🤖 AI Financial Assistant",
        font=("Arial", 24, "bold"),
        bg="white",
        fg="#00695C"
    )

    title.pack(pady=15)

    chat = scrolledtext.ScrolledText(
        window,
        width=100,
        height=28,
        font=("Arial", 11),
        wrap=tk.WORD
    )

    chat.pack(
        padx=15,
        pady=10,
        fill="both",
        expand=True
    )

    chat.insert(
        tk.END,
        "🤖 AI Assistant:\n\n"
        "Hello! 👋\n"
        "I'm your AI Financial Assistant.\n\n"
        "Ask me about your actual financial data.\n\n"
        "Try:\n"
        "• What is my total income?\n"
        "• How much did I spend?\n"
        "• What is my balance?\n"
        "• Analyze my spending\n"
        "• What is my financial health score?\n"
        "• What is my biggest expense?\n"
        "• How can I save money?\n"
        "• Give me a budget\n\n"
    )

    input_frame = tk.Frame(
        window,
        bg="white"
    )

    input_frame.pack(
        fill="x",
        padx=15,
        pady=10
    )

    user_entry = tk.Entry(
        input_frame,
        font=("Arial", 13)
    )

    user_entry.pack(
        side=tk.LEFT,
        fill="x",
        expand=True,
        ipady=8
    )

    def send():

        user = user_entry.get().strip()

        if user == "":
            return

        chat.insert(
            tk.END,
            "You : " + user + "\n\n"
        )

        reply = get_response(user)

        chat.insert(
            tk.END,
            "AI : " + reply + "\n\n"
        )

        chat.see(tk.END)

        user_entry.delete(0, tk.END)

        user_entry.focus()

    send_button = tk.Button(
        input_frame,
        text="Send",
        command=send,
        bg="green",
        fg="white",
        font=("Arial", 11, "bold"),
        width=12
    )

    send_button.pack(
        side=tk.RIGHT,
        padx=(10, 0)
    )

    user_entry.bind(
        "<Return>",
        lambda event: send()
    )

    user_entry.focus()