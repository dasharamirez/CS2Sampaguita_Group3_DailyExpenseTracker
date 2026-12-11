# Daily Expense Tracker

## 1. Project Title
**Project Name:** Daily Expense Tracker

## 2. Brief Description
The Daily Expense Tracker is an application that helps users record and manage their daily expenses. Users can add, view, edit, and delete their expense records. It can also calculate their total spending and show where most of their money goes.

## 3. Problem Statement

**Problem Identified:**

Some people have difficulty keeping track of their daily expenses. They sometimes forget how much money they spend, making it harder to manage their budget. This application can help users organize their expenses and become more aware of their spending habits.

**Target Users / Beneficiaries:**

Students and other people who want to monitor and manage their daily spending.

## 4. Outline of Features

| Feature | Description | Persistent Data Used |
|---|---|---|
| Add Expense | Allow users to record their expenses. | Date, category, amount, description |
| View Records | Show all saved expense records. | Saved expense records |
| Edit Expense | Allow users to update existing records. | Updated expense information |
| Delete Expense | Allow users to remove records. | Saved expense records |
| Expense Summary | Calculate total spending and show expenses by category. | Expense amounts and categories |

## 5. Description of Data to be Collected and Stored as Persistent Data

| Data Field | Description | Purpose / Use |
|---|---|---|
| Date | Date of expense | To organize records by date |
| Category | Type of expense | To group expenses |
| Amount | Money spent | To calculate total spending |
| Description | Details about the expense | To identify each expense |

## 6. Sample Wireframe of the Application

![Daily Expense Tracker Flowchart](DailyExpenseTrackerFlowchart.png) 

The flowchart shows how users navigate the main menu and access the Add Expense, View Records, and View Summary features.

Start → Main Menu → Choose Feature

- Add Expense → Enter Date, Category, Amount, and Description → Save Record
- View Records → Display Saved Expenses
- Edit Expense → Select Record → Update Details
- Delete Expense → Select Record → Remove Record
- Expense Summary → Calculate Total Spending and Spending by Category → Display Summary

After completing an action, return to the Main Menu. If the user chooses Exit, end the program.

**Expected Output:**

Example Expense Summary:

```text
================================
        EXPENSE SUMMARY
================================
Total Spending: PHP 225.00

Spending by Category:
Food: PHP 120.00
School: PHP 75.00
Transportation: PHP 30.00

Highest Expense: Lunch - PHP 120.00
================================
```

**Screen Description:**

- Screen 1: Displays the available options: Add Expense, View Records, Edit Expense, Delete Expense, and View Summary.
- Screen 2: Allows users to enter expense details such as date, category, amount, and description.
- Screen 3: Displays saved expenses and allows users to edit or delete existing records.
- Screen 4: Displays the total spending, spending by category, and highest expense.

## 7. Task Schedule and Assigned Team Members

| Task / Activity | Assigned Member(s) | Target Date | Status |
|---|---|---|---|
| Project Planning | Dasha Ramirez | 12/9/2026 | Completed |
| Feature Development | Jadel Calapit | 12/9/2026 | Completed |
| Data Design | Xavier Magundayao | 12/9/2026 | Completed |
| Wireframe Creation | Dasha Ramirez | 12/9/2026 | Completed |
| Documentation | Nathaniel Ursulum | 12/9/2026 | In Progress |

## 8. Additional Notes / Considerations

- The application will be developed using Python.
- Expense records will be saved in a JSON file so they can still be accessed when the program is reopened.
- The program will check user inputs to make sure the date, category, and amount are valid.
- The application will have a simple and user-friendly GUI interface and menu.
- The program will use functions, loops, and lists to organize and manage expense records.

## GitHub Repository Link

[(To be added after copying the repository link.)](https://github.com/dasharamirez/CS2Sampaguita_Group3_DailyExpenseTracker)
