import datetime

# Simulating a database using a dictionary to store user goals
# Structure: { UserID: { 'target_amount': float, 'target_date': date, 'amount_saved': float, 'status': str } }
savings_database = {}

def createSavingsGoal(UserID, TargetAmount, TargetDate):
    """
    Corresponds to FUNCTION createSavingsGoal
    Initializes a new savings goal for the user.
    """
    # SET AmountSaved TO 0
    # SET GoalStatus TO "IN PROGRESS"
    amount_saved = 0
    goal_status = "IN PROGRESS"

    # STORE (UserID, TargetAmount, TargetDate, AmountSaved, GoalStatus)
    #Store this as a dictionary entry in our simulated database
    savings_database[UserID] = {
        'target_amount': TargetAmount,
        'target_date': TargetDate,
        'amount_saved': amount_saved,
        'status': goal_status
    }

    # ADD goal TO GoalList (Done by adding to the database dictionary)

    # RETURN "Savings goal created successfully"
    return "Savings goal created successfully"

def updateSavings(UserID, DepositAmount):
    """
    Corresponds to FUNCTION updateSavings
    Adds a deposit to the user's current savings.
    """
    # IF DepositAmount <= 0 THEN
    if DepositAmount <= 0:
        # DISPLAY "Error: Deposit amount must be positive"
        print("Error: Deposit amount must be positive")
        # RETURN
        return None

    # RETRIEVE AmountSaved FROM database USING UserID
    if UserID not in savings_database:
        print("Error: User ID not found.")
        return None
        
    current_data = savings_database[UserID]
    amount_saved = current_data['amount_saved']

    # SET AmountSaved TO AmountSaved + DepositAmount
    amount_saved += DepositAmount

    # UPDATE AmountSaved IN database
    savings_database[UserID]['amount_saved'] = amount_saved

    # RETURN AmountSaved
    return amount_saved

def calculateProgress(UserID):
    """
    Corresponds to FUNCTION calculateProgress
    Calculates the percentage of the goal achieved.
    """
    # RETRIEVE AmountSaved, TargetAmount USING UserID
    if UserID not in savings_database:
        return 0.0
        
    current_data = savings_database[UserID]
    amount_saved = current_data['amount_saved']
    target_amount = current_data['target_amount']

    # SET Progress TO (AmountSaved / TargetAmount) * 100
    # Avoid division by zero
    if target_amount == 0:
        progress = 0.0
    else:
        progress = (amount_saved / target_amount) * 100

    # RETURN Progress
    return progress

def checkGoalStatus(UserID):
    """
    Corresponds to FUNCTION checkGoalStatus
    Determines if the goal is achieved, failed, or in progress based on amount and date.
    """
    # RETRIEVE AmountSaved, TargetAmount, TargetDate USING UserID
    if UserID not in savings_database:
        return "USER NOT FOUND"

    current_data = savings_database[UserID]
    amount_saved = current_data['amount_saved']
    target_amount = current_data['target_amount']
    target_date = current_data['target_date']

    # SET CurrentDate TO TODAY
    current_date = datetime.date.today()

    # IF AmountSaved >= TargetAmount THEN
    if amount_saved >= target_amount:
        # SET GoalStatus TO "ACHIEVED"
        goal_status = "ACHIEVED"
        
    # ELSE IF CurrentDate > TargetDate THEN
    elif current_date > target_date:
        # SET GoalStatus TO "NOT ACHIEVED"
        goal_status = "NOT ACHIEVED"
        
    # ELSE
    else:
        # SET GoalStatus TO "IN PROGRESS"
        goal_status = "IN PROGRESS"

    # Update the status in the database as well
    savings_database[UserID]['status'] = goal_status

    # RETURN GoalStatus
    return goal_status

def sendNotification(UserID):
    """
    Corresponds to FUNCTION sendNotification
    Alerts the user if the deadline is approaching and goal is not met.
    """
    # RETRIEVE TargetDate, AmountSaved, TargetAmount USING UserID
    if UserID not in savings_database:
        return

    current_data = savings_database[UserID]
    target_date = current_data['target_date']
    amount_saved = current_data['amount_saved']
    target_amount = current_data['target_amount']

    # SET CurrentDate TO TODAY
    current_date = datetime.date.today()
    
    # SET DaysRemaining TO TargetDate - CurrentDate
    # .days extracts the integer number of days from the timedelta object
    days_remaining = (target_date - current_date).days

    # IF DaysRemaining < 7 AND AmountSaved < TargetAmount THEN
    if days_remaining < 7 and amount_saved < target_amount:
        
        # COMPOSE Message
        message = "Your savings goal deadline is approaching and your target has not been met."

        # SEND Message TO UserID (Simulated by printing to console)
        print(f"NOTIFICATION FOR USER {UserID}: {message}")

# MAIN PROGRAM
if __name__ == "__main__":
    # DISPLAY "Welcome to the Savings Goal Tracker"
    print("Welcome to the Savings Goal Tracker")

    # INPUT UserID
    # use input() to get data from the user
    # N/B: TargetDate expects year-month-date format for this script
    user_id = input("Enter UserID: ")
    
    # INPUT TargetAmount
    try:
        target_amount = float(input("Enter Target Amount: "))
    except ValueError:
        print("Invalid amount. Exiting.")
        exit()

    # INPUT TargetDate
    date_str = input("Enter Target Date (YYYY-MM-DD): ")
    try:
        target_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date format. Exiting.")
        exit()

    # CALL createSavingsGoal(UserID, TargetAmount, TargetDate)
    result = createSavingsGoal(user_id, target_amount, target_date)
    print(result)

    # LOOP (While True in Python)
    while True:
        # DISPLAY Menu Options
        print("\n--- Menu ---")
        print("1 - Add Savings")
        print("2 - View Progress")
        print("3 - Check Goal Status")
        print("4 - Exit")

        # Input Choice
        choice = input("Enter Choice: ")

        # if choice = 1 THEN
        if choice == '1':
            # input DepositAmount
            try:
                deposit_amount = float(input("Enter Deposit Amount: "))
                # UpdateSavings(UserID, DepositAmount)
                new_total = updateSavings(user_id, deposit_amount)
                if new_total is not None:
                    print(f"New Total Saved: {new_total}")
            except ValueError:
                print("Invalid amount entered.")

        # if-else Choice = 2 THEN
        elif choice == '2':
            # Progress <- calculateProgress(UserID)
            progress = calculateProgress(user_id)
            # DISPLAY "Savings Progress: ", Progress, "%"
            print(f"Savings Progress: {progress:.2f}%")

        # elif choice = 3 THEN
        elif choice == 3:
            # Status <- checkGoalStatus(UserID)
            status = checkGoalStatus(user_id)
            # DISPLAY "Goal Status: ", Status
            print(f"Goal Status: {status}")
            # CALL sendNotification(UserID)
            sendNotification(user_id)

        # ELSE IF Choice = 4 THEN
        elif choice == 4:
            # exit loop
            print("Exiting program.")
            break

        # ELSE
        else:
            # DISPLAY "Invalid option. Please try again."
            print("Invalid option. Please try again.")

    # STOP
    