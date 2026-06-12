# 💰 Expense Tracker App

A comprehensive expense tracking application built with Python Tkinter. Monitor your spending, analyze expenses by category, and maintain control of your finances with ease.

## Features

✨ **Core Features**
- Add expenses with description, amount, and category
- Categorize expenses (Food, Transport, Shopping, Bills, Entertainment, Health, Education, Other)
- View total spending overview
- Track number of expenses
- Delete individual expenses
- Filter expenses by category
- Persistent data storage (saves to JSON file)
- Automatic date tracking for each expense

📊 **Analysis & Reporting**
- Category-wise expense summary
- Visual breakdown of expenses by category
- Total spending calculation
- Expense count tracking
- Quick category statistics

🎨 **Design Features**
- Modern dark theme with cyan accents
- Color-coded category display
- Intuitive card-based layout
- Responsive interface
- Professional typography

## Interface Preview

![Expense Tracker App Interface](UI.png)

## Technical Details

**Technology Stack**
- Python 3.x
- Tkinter (GUI framework)
- JSON (data persistence)
- datetime (timestamp tracking)

**Color Scheme**
- Background: Dark Navy (`#0a0a1a`)
- Secondary: Deep Blue (`#1a1a2e`)
- Cards: Navy Blue (`#16213e`)
- Primary Accent: Cyan (`#00b4d8`)
- Secondary Accent: Blue (`#0077b6`)
- Success: Green (`#2ecc71`)
- Warning: Orange (`#f39c12`)
- Danger: Red (`#e74c3c`)
- Income: Green (`#2ecc71`)
- Expense: Red (`#e74c3c`)
- Text: White (`#ffffff`)

## How to Use

1. **Run the application:**
   ```bash
   python expense_tracker_app.py
   ```

2. **Add an Expense:**
   - Enter a description (e.g., "Grocery Shopping")
   - Enter the amount spent
   - Select a category from the dropdown
   - Click "Add Expense" or press Enter

3. **View Expenses:**
   - See all expenses in the list below
   - View total spending at the top
   - Check expense count in the summary section

4. **Manage Expenses:**
   - Click the delete button next to any expense to remove it
   - Filter expenses by category using the category buttons
   - Refresh to recalculate totals

5. **View Summary:**
   - Check total expenses in the header
   - See category breakdown in the summary section
   - Track how much you've spent overall

## Data Storage

Expenses are automatically saved to `expenses.json` in the application directory. This ensures your data persists between sessions.

**Data Format:**
```json
[
  {
    "description": "Coffee",
    "amount": 5.50,
    "category": "Food",
    "date": "2024-01-15"
  },
  ...
]
```

## Categories

- 🍕 **Food** - Groceries, restaurants, meals
- 🚗 **Transport** - Gas, public transit, parking
- 🛍️ **Shopping** - Clothes, accessories, personal items
- 📄 **Bills** - Utilities, subscriptions, rent
- 🎬 **Entertainment** - Movies, games, events
- 🏥 **Health** - Medical, fitness, wellness
- 📚 **Education** - Courses, books, training
- 📋 **Other** - Miscellaneous expenses

## Requirements

- Python 3.x
- tkinter (usually comes with Python)

## Installation

No external dependencies needed!

```bash
# Run the application:
python expense_tracker_app.py
```

## File Structure

```
expense_tracker_app/
├── expense_tracker_app.py    # Main application
├── expenses.json            # Data storage (auto-created)
├── README.md               # Documentation
└── UI.png                  # Interface screenshot
```

## Tips for Better Expense Tracking

💡 **Best Practices**
- Add expenses regularly throughout the day
- Use clear, descriptive names for expenses
- Assign correct categories for better analysis
- Review your spending patterns weekly
- Set a monthly budget based on trends

## License

This project is free to use and modify.

---

**Created with ❤️ using Python & Tkinter**
