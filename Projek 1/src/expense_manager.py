import csv
import datetime
import os
import uuid
from collections import defaultdict

class ExpenseManager:
    def __init__(self, filename="expenses.csv"):
        self.filename = filename
        self.expenses = []
        self.load_data()

    def load_data(self):
        if os.path.exists(self.filename):
            with open(self.filename, 'r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Backward compatibility for old data without ID
                    expense_id = row.get('id', str(uuid.uuid4()))
                    self.expenses.append({
                        'id': expense_id,
                        'timestamp': row['timestamp'],
                        'amount': float(row['amount']),
                        'description': row['description']
                    })

    def save_data(self):
        with open(self.filename, 'w', newline='', encoding='utf-8') as file:
            fieldnames = ['id', 'timestamp', 'amount', 'description']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for expense in self.expenses:
                writer.writerow(expense)

    def add_expense(self, amount, description):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        expense_id = str(uuid.uuid4())
        self.expenses.append({
            'id': expense_id,
            'timestamp': timestamp,
            'amount': amount,
            'description': description
        })
        self.save_data()
        return expense_id

    def get_history(self):
        return self.expenses[::-1]  # Return reversed list for latest first

    def get_expense_by_id(self, expense_id):
        for expense in self.expenses:
            if expense['id'] == expense_id:
                return expense
        return None

    def edit_expense(self, expense_id, new_amount, new_description):
        for i, expense in enumerate(self.expenses):
            if expense['id'] == expense_id:
                self.expenses[i]['amount'] = new_amount
                self.expenses[i]['description'] = new_description
                self.expenses[i]['timestamp'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.save_data()
                return True
        return False

    def delete_expense(self, expense_id):
        self.expenses = [exp for exp in self.expenses if exp['id'] != expense_id]
        self.save_data()
        return True

    def calculate_average(self, period='monthly'):
        period_data = defaultdict(list)
        
        for expense in self.expenses:
            dt = datetime.datetime.strptime(expense['timestamp'], "%Y-%m-%d %H:%M:%S")
            
            if period == 'daily':
                key = dt.strftime("%Y-%m-%d")
            elif period == 'monthly':
                key = dt.strftime("%Y-%m (%B %Y)")
            elif period == 'yearly':
                key = dt.strftime("%Y")
            else:
                raise ValueError("Period harus: daily, monthly, atau yearly")
                
            period_data[key].append(expense['amount'])
        
        averages = []
        for period_key, amounts in period_data.items():
            averages.append({
                'period': period_key,
                'average': sum(amounts) / len(amounts),
                'count': len(amounts)
            })
        
        # Sort by period
        if period == 'daily':
            averages.sort(key=lambda x: x['period'], reverse=True)
        elif period == 'monthly':
            averages.sort(key=lambda x: datetime.datetime.strptime(x['period'].split(' (')[0], "%Y-%m"), reverse=True)
        elif period == 'yearly':
            averages.sort(key=lambda x: x['period'], reverse=True)
            
        return averages

    def get_statistics(self):
        if not self.expenses:
            return {
                'total': 0,
                'count': 0,
                'avg_per_entry': 0
            }
        
        total = sum(exp['amount'] for exp in self.expenses)
        count = len(self.expenses)
        avg_per_entry = total / count
        
        return {
            'total': total,
            'count': count,
            'avg_per_entry': avg_per_entry
        }