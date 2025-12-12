import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import tkinter.font as tkFont
from expense_manager import ExpenseManager
from icons import Icons
from datetime import datetime

class EditExpenseDialog:
    def __init__(self, parent, initial_amount, initial_description):
        self.top = tk.Toplevel(parent)
        self.top.title(f"{Icons.EDIT} Edit Expense")
        self.top.geometry("400x250")
        self.top.resizable(False, False)
        self.top.transient(parent)
        self.top.grab_set()
        
        # Style
        self.top.configure(bg='#f8fafc')
        
        self.result = None
        
        # Center the dialog
        parent_x = parent.winfo_rootx()
        parent_y = parent.winfo_rooty()
        parent_width = parent.winfo_width()
        parent_height = parent.winfo_height()
        dialog_width = 400
        dialog_height = 250
        
        position_x = parent_x + (parent_width - dialog_width) // 2
        position_y = parent_y + (parent_height - dialog_height) // 2
        
        self.top.geometry(f"{dialog_width}x{dialog_height}+{position_x}+{position_y}")
        
        # Header
        header_frame = tk.Frame(self.top, bg='#3b82f6', height=50)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        tk.Label(header_frame, text="Edit Expense", 
                font=('Segoe UI', 14, 'bold'), 
                fg='white', bg='#3b82f6').pack(pady=10)
        
        # Content
        content_frame = tk.Frame(self.top, bg='#f8fafc', padx=20, pady=20)
        content_frame.pack(fill='both', expand=True)
        
        # Amount
        tk.Label(content_frame, text="Amount (Rp):", 
                font=('Segoe UI', 10, 'bold'), 
                bg='#f8fafc', fg='#1e293b').grid(row=0, column=0, sticky='w', pady=(0, 5))
        
        self.amount_entry = tk.Entry(content_frame, font=('Segoe UI', 11), 
                                    bg='white', bd=2, relief='solid', width=30)
        self.amount_entry.insert(0, str(initial_amount))
        self.amount_entry.grid(row=1, column=0, columnspan=2, pady=(0, 15), sticky='ew')
        
        # Description
        tk.Label(content_frame, text="Description:", 
                font=('Segoe UI', 10, 'bold'), 
                bg='#f8fafc', fg='#1e293b').grid(row=2, column=0, sticky='w', pady=(0, 5))
        
        self.desc_entry = tk.Entry(content_frame, font=('Segoe UI', 11), 
                                  bg='white', bd=2, relief='solid', width=30)
        self.desc_entry.insert(0, initial_description)
        self.desc_entry.grid(row=3, column=0, columnspan=2, pady=(0, 20), sticky='ew')
        
        # Buttons
        button_frame = tk.Frame(content_frame, bg='#f8fafc')
        button_frame.grid(row=4, column=0, columnspan=2, sticky='e')
        
        tk.Button(button_frame, text=f"{Icons.CANCEL} Cancel", 
                 command=self.cancel,
                 font=('Segoe UI', 10),
                 bg='#ef4444', fg='white',
                 activebackground='#dc2626',
                 relief='flat',
                 padx=15, pady=8).pack(side='right', padx=5)
        
        tk.Button(button_frame, text=f"{Icons.SAVE} Save Changes", 
                 command=self.save,
                 font=('Segoe UI', 10, 'bold'),
                 bg='#10b981', fg='white',
                 activebackground='#059669',
                 relief='flat',
                 padx=15, pady=8).pack(side='right')
        
        self.amount_entry.focus()
        self.amount_entry.select_range(0, tk.END)
        
        # Bind Enter key to save
        self.top.bind('<Return>', lambda e: self.save())
        self.top.bind('<Escape>', lambda e: self.cancel())
        
    def save(self):
        try:
            amount = float(self.amount_entry.get())
            description = self.desc_entry.get().strip()
            
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than 0")
                return
                
            if not description:
                messagebox.showerror("Error", "Description is required")
                return
                
            self.result = (amount, description)
            self.top.destroy()
        except ValueError:
            messagebox.showerror("Error", "Amount must be a valid number")
            
    def cancel(self):
        self.result = None
        self.top.destroy()

class ScrollableFrame(ttk.Frame):
    """A scrollable frame widget"""
    def __init__(self, parent, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        
        # Create canvas and scrollbars
        self.canvas = tk.Canvas(self, borderwidth=0, highlightthickness=0)
        self.v_scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.h_scrollbar = ttk.Scrollbar(self, orient="horizontal", command=self.canvas.xview)
        
        self.scrollable_frame = ttk.Frame(self.canvas)
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas_window = self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        
        self.canvas.configure(yscrollcommand=self.v_scrollbar.set, xscrollcommand=self.h_scrollbar.set)
        
        # Bind mousewheel events
        self.canvas.bind("<Configure>", self._on_canvas_configure)
        self.scrollable_frame.bind("<Enter>", self._bind_mousewheel)
        self.scrollable_frame.bind("<Leave>", self._unbind_mousewheel)
        
        # Grid layout
        self.canvas.grid(row=0, column=0, sticky="nsew")
        self.v_scrollbar.grid(row=0, column=1, sticky="ns")
        self.h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
    def _on_canvas_configure(self, event):
        """Update canvas window width when canvas is resized"""
        self.canvas.itemconfig(self.canvas_window, width=event.width)
        
    def _bind_mousewheel(self, event):
        """Bind mousewheel to canvas when entering scrollable frame"""
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind_all("<Button-4>", self._on_mousewheel)
        self.canvas.bind_all("<Button-5>", self._on_mousewheel)
        
    def _unbind_mousewheel(self, event):
        """Unbind mousewheel when leaving scrollable frame"""
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")
        
    def _on_mousewheel(self, event):
        """Handle mousewheel scrolling"""
        if event.num == 5 or event.delta == -120:
            self.canvas.yview_scroll(1, "units")
        if event.num == 4 or event.delta == 120:
            self.canvas.yview_scroll(-1, "units")

class ExpenseApp:
    def __init__(self):
        self.root = tk.Tk()
        self.manager = ExpenseManager()
        self.selected_ids = set()
        
        # Setup paths untuk executable
        self.setup_paths()
        self.setup_styles()
        self.setup_gui()

    def setup_paths(self):
        """Setup paths untuk executable atau development mode"""
        if getattr(sys, 'frozen', False):
            # Running as executable
            self.base_path = sys._MEIPASS
        else:
            # Running as script
            self.base_path = os.path.dirname(os.path.abspath(__file__))
        
        # Path untuk GUI folder
        self.gui_path = os.path.join(self.base_path, 'GUI')


    def __init__(self):
        self.root = tk.Tk()
        self.manager = ExpenseManager()
        self.selected_ids = set()
        self.setup_styles()
        self.setup_gui()
        
    def setup_styles(self):
        # Define colors
        self.colors = {
            'primary': '#3b82f6',
            'secondary': '#10b981',
            'accent': '#8b5cf6',
            'danger': '#ef4444',
            'warning': '#f59e0b',
            'background': '#f8fafc',
            'card': '#ffffff',
            'border': '#e2e8f0',
            'text': '#1e293b',
            'muted': '#64748b',
            'success': '#10b981',
            'info': '#3b82f6'
        }
        
    def format_rupiah(self, amount):
        """Format number as Indonesian Rupiah"""
        if amount == 0:
            return "Rp 0"
        return f"Rp {amount:,.0f}".replace(',', '.')
    
    def create_header(self, parent):
        # Header Frame
        header_frame = tk.Frame(parent, bg=self.colors['primary'], height=100)
        header_frame.pack(fill='x', padx=20, pady=(20, 10))
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(header_frame, 
                              text="MONTHLY EXPENSE DASHBOARD",
                              font=('Segoe UI', 24, 'bold'),
                              fg='white',
                              bg=self.colors['primary'])
        title_label.pack(expand=True, pady=20)
        
        return header_frame
    
    def create_input_section(self, parent):
        # Input Section Frame
        input_frame = tk.LabelFrame(parent, 
                                   text=f" {Icons.PLUS} Add New Expense",
                                   font=('Segoe UI', 12, 'bold'),
                                   bg=self.colors['card'],
                                   fg=self.colors['text'],
                                   padx=20, pady=15,
                                   relief='solid',
                                   bd=1)
        input_frame.pack(fill='x', padx=20, pady=10)
        
        # Input Grid
        input_grid = tk.Frame(input_frame, bg=self.colors['card'])
        input_grid.pack(fill='x')
        
        # Amount
        tk.Label(input_grid, text="Amount (Rp):", 
                font=('Segoe UI', 10, 'bold'),
                bg=self.colors['card'],
                fg=self.colors['text']).grid(row=0, column=0, sticky='w', pady=5)
        
        self.amount_entry = tk.Entry(input_grid, 
                                    font=('Segoe UI', 11),
                                    bg='white',
                                    bd=2,
                                    relief='solid',
                                    width=25)
        self.amount_entry.grid(row=0, column=1, padx=(10, 20), pady=5, sticky='w')
        
        # Description
        tk.Label(input_grid, text="Description:", 
                font=('Segoe UI', 10, 'bold'),
                bg=self.colors['card'],
                fg=self.colors['text']).grid(row=1, column=0, sticky='w', pady=5)
        
        self.desc_entry = tk.Entry(input_grid, 
                                  font=('Segoe UI', 11),
                                  bg='white',
                                  bd=2,
                                  relief='solid',
                                  width=25)
        self.desc_entry.grid(row=1, column=1, padx=(10, 20), pady=5, sticky='w')
        
        # Configure grid columns for responsiveness
        input_grid.grid_columnconfigure(0, weight=0)
        input_grid.grid_columnconfigure(1, weight=1)
        
        # Add Expense Button
        button_frame = tk.Frame(input_frame, bg=self.colors['card'])
        button_frame.pack(fill='x', pady=(10, 0))
        
        self.add_button = tk.Button(button_frame,
                                   text=f"{Icons.PLUS} Add Expense",
                                   command=self.add_expense,
                                   font=('Segoe UI', 10, 'bold'),
                                   bg=self.colors['primary'],
                                   fg='white',
                                   activebackground='#2563eb',
                                   relief='flat',
                                   padx=20,
                                   pady=10)
        self.add_button.pack(side='right')
        
        # Bind Enter key to add expense
        self.desc_entry.bind('<Return>', lambda e: self.add_expense())
        
        return input_frame
    
    def create_average_section(self, parent):
        # Average Section Frame
        avg_frame = tk.LabelFrame(parent,
                                 text=f" {Icons.TRENDING_UP} Average Spending",
                                 font=('Segoe UI', 12, 'bold'),
                                 bg=self.colors['card'],
                                 fg=self.colors['text'],
                                 padx=20, pady=15,
                                 relief='solid',
                                 bd=1)
        avg_frame.pack(fill='x', padx=20, pady=10)
        
        # Period Selection
        period_frame = tk.Frame(avg_frame, bg=self.colors['card'])
        period_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(period_frame, text="Select Period:",
                font=('Segoe UI', 10, 'bold'),
                bg=self.colors['card'],
                fg=self.colors['text']).pack(side='left')
        
        self.period_var = tk.StringVar(value="monthly")
        self.period_var.trace('w', self.on_period_change)
        
        # Radio buttons in a frame for better layout
        periods_frame = tk.Frame(period_frame, bg=self.colors['card'])
        periods_frame.pack(side='left', padx=10, fill='x', expand=True)
        
        # Create radio buttons with proper spacing
        daily_rb = tk.Radiobutton(periods_frame, text="Daily", variable=self.period_var,
                                 value="daily", bg=self.colors['card'],
                                 font=('Segoe UI', 10), command=self.on_period_change)
        daily_rb.pack(side='left', padx=(0, 15))
        
        monthly_rb = tk.Radiobutton(periods_frame, text="Monthly", variable=self.period_var,
                                   value="monthly", bg=self.colors['card'],
                                   font=('Segoe UI', 10), command=self.on_period_change)
        monthly_rb.pack(side='left', padx=(0, 15))
        
        yearly_rb = tk.Radiobutton(periods_frame, text="Yearly", variable=self.period_var,
                                  value="yearly", bg=self.colors['card'],
                                  font=('Segoe UI', 10), command=self.on_period_change)
        yearly_rb.pack(side='left')
        
        # Statistics Cards in a responsive grid
        stats_frame = tk.Frame(avg_frame, bg=self.colors['card'])
        stats_frame.pack(fill='x', pady=(0, 20))
        
        # Create cards
        self.total_card = self.create_stat_card(stats_frame, "Total Expenses", "Rp 0", 0)
        self.count_card = self.create_stat_card(stats_frame, "Number of Entries", "0", 1)
        self.avg_card = self.create_stat_card(stats_frame, "Average per Entry", "Rp 0", 2)
        
        # Use grid with weights for responsiveness
        self.total_card.grid(row=0, column=0, padx=(0, 10), sticky='ew')
        self.count_card.grid(row=0, column=1, padx=5, sticky='ew')
        self.avg_card.grid(row=0, column=2, padx=(10, 0), sticky='ew')
        
        # Configure grid columns to be responsive
        stats_frame.grid_columnconfigure(0, weight=1)
        stats_frame.grid_columnconfigure(1, weight=1)
        stats_frame.grid_columnconfigure(2, weight=1)
        
        # Breakdown Section with scrollable area
        breakdown_frame = tk.Frame(avg_frame, bg=self.colors['card'])
        breakdown_frame.pack(fill='both', expand=True)
        
        tk.Label(breakdown_frame, text="Breakdown by period:",
                font=('Segoe UI', 10, 'bold'),
                bg=self.colors['card'],
                fg=self.colors['muted']).pack(anchor='w', pady=(0, 10))
        
        # Create a canvas for scrollable breakdown list
        breakdown_canvas = tk.Canvas(breakdown_frame, bg=self.colors['card'], 
                                    height=100, highlightthickness=0)
        breakdown_scrollbar = tk.Scrollbar(breakdown_frame, orient='vertical', 
                                          command=breakdown_canvas.yview)
        
        self.breakdown_inner_frame = tk.Frame(breakdown_canvas, bg=self.colors['card'])
        self.breakdown_inner_frame.bind('<Configure>', 
                                       lambda e: breakdown_canvas.configure(
                                           scrollregion=breakdown_canvas.bbox('all')))
        
        breakdown_canvas.create_window((0, 0), window=self.breakdown_inner_frame, anchor='nw')
        breakdown_canvas.configure(yscrollcommand=breakdown_scrollbar.set)
        
        breakdown_canvas.pack(side='left', fill='both', expand=True)
        breakdown_scrollbar.pack(side='right', fill='y')
        
        # Bind mousewheel to breakdown canvas
        breakdown_canvas.bind("<Enter>", lambda e: breakdown_canvas.bind_all("<MouseWheel>", 
            lambda event: breakdown_canvas.yview_scroll(int(-1*(event.delta/120)), "units")))
        breakdown_canvas.bind("<Leave>", lambda e: breakdown_canvas.unbind_all("<MouseWheel>"))
        
        return avg_frame
    
    def create_stat_card(self, parent, title, value, col):
        card = tk.Frame(parent, bg=self.colors['card'], 
                       relief='solid', bd=1, padx=15, pady=10)
        
        # Title
        title_label = tk.Label(card, text=title,
                              font=('Segoe UI', 9),
                              bg=self.colors['card'],
                              fg=self.colors['muted'])
        title_label.pack(anchor='w')
        
        # Value (will be updated)
        value_label = tk.Label(card, text=value,
                              font=('Segoe UI', 16, 'bold'),
                              bg=self.colors['card'],
                              fg=self.colors['text'])
        value_label.pack(anchor='w', pady=(5, 0))
        
        # Store reference to update later
        if col == 0:
            self.total_label = value_label
        elif col == 1:
            self.count_label = value_label
        elif col == 2:
            self.avg_label = value_label
        
        return card
    
    def create_history_section(self, parent):
        # History Section Frame
        history_frame = tk.LabelFrame(parent,
                                     text=f" {Icons.HISTORY} Expense History",
                                     font=('Segoe UI', 12, 'bold'),
                                     bg=self.colors['card'],
                                     fg=self.colors['text'],
                                     padx=20, pady=15,
                                     relief='solid',
                                     bd=1)
        history_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        # Configure history frame to expand
        history_frame.grid_rowconfigure(1, weight=1)
        
        # Toolbar with buttons
        toolbar_frame = tk.Frame(history_frame, bg=self.colors['card'])
        toolbar_frame.grid(row=0, column=0, columnspan=2, sticky='ew', pady=(0, 15))
        
        # Left side buttons
        left_button_frame = tk.Frame(toolbar_frame, bg=self.colors['card'])
        left_button_frame.pack(side='left')
        
        # Edit Selected Button
        self.edit_button = tk.Button(left_button_frame,
                                    text=f"{Icons.EDIT} Edit Selected",
                                    command=self.edit_selected,
                                    font=('Segoe UI', 10),
                                    bg=self.colors['warning'],
                                    fg='white',
                                    activebackground='#d97706',
                                    relief='flat',
                                    padx=15,
                                    pady=8,
                                    state='disabled')
        self.edit_button.pack(side='left', padx=(0, 10))
        
        # Delete Selected Button
        self.delete_button = tk.Button(left_button_frame,
                                      text=f"{Icons.DELETE} Delete Selected",
                                      command=self.delete_selected,
                                      font=('Segoe UI', 10),
                                      bg=self.colors['danger'],
                                      fg='white',
                                      activebackground='#dc2626',
                                      relief='flat',
                                      padx=15,
                                      pady=8,
                                      state='disabled')
        self.delete_button.pack(side='left')
        
        # Right side buttons and labels
        right_frame = tk.Frame(toolbar_frame, bg=self.colors['card'])
        right_frame.pack(side='right')
        
        # Selected count label
        self.selected_label = tk.Label(right_frame,
                                      text="0 selected",
                                      font=('Segoe UI', 9),
                                      bg=self.colors['card'],
                                      fg=self.colors['muted'])
        self.selected_label.pack(side='right', padx=(0, 20))
        
        # Refresh Button
        refresh_button = tk.Button(right_frame,
                                  text=f"{Icons.REFRESH} Refresh",
                                  command=self.refresh_data,
                                  font=('Segoe UI', 10),
                                  bg=self.colors['secondary'],
                                  fg='white',
                                  activebackground='#059669',
                                  relief='flat',
                                  padx=15,
                                  pady=8)
        refresh_button.pack(side='right')
        
        # History Table with scrollable area
        table_container = tk.Frame(history_frame, bg=self.colors['card'])
        table_container.grid(row=1, column=0, columnspan=2, sticky='nsew', pady=(0, 10))
        
        # Create Treeview with scrollbars
        columns = ('select', 'no', 'date', 'time', 'amount', 'description')
        
        self.history_tree = ttk.Treeview(table_container, columns=columns, 
                                        show='headings', height=10)
        
        # Create scrollbars
        tree_v_scrollbar = ttk.Scrollbar(table_container, orient='vertical', 
                                        command=self.history_tree.yview)
        tree_h_scrollbar = ttk.Scrollbar(table_container, orient='horizontal', 
                                        command=self.history_tree.xview)
        
        self.history_tree.configure(yscrollcommand=tree_v_scrollbar.set,
                                   xscrollcommand=tree_h_scrollbar.set)
        
        # Define headings
        self.history_tree.heading('select', text='')
        self.history_tree.heading('no', text='No')
        self.history_tree.heading('date', text='Date')
        self.history_tree.heading('time', text='Time')
        self.history_tree.heading('amount', text='Amount')
        self.history_tree.heading('description', text='Description')
        
        # Define columns with minimum widths
        self.history_tree.column('select', width=50, anchor='center', minwidth=40)
        self.history_tree.column('no', width=50, anchor='center', minwidth=40)
        self.history_tree.column('date', width=100, anchor='center', minwidth=80)
        self.history_tree.column('time', width=80, anchor='center', minwidth=60)
        self.history_tree.column('amount', width=120, anchor='e', minwidth=100)
        self.history_tree.column('description', width=300, minwidth=150)
        
        # Grid layout for treeview and scrollbars
        self.history_tree.grid(row=0, column=0, sticky='nsew')
        tree_v_scrollbar.grid(row=0, column=1, sticky='ns')
        tree_h_scrollbar.grid(row=1, column=0, sticky='ew')
        
        # Configure grid weights
        table_container.grid_rowconfigure(0, weight=1)
        table_container.grid_columnconfigure(0, weight=1)
        
        # Configure tags for alternating row colors
        self.history_tree.tag_configure('oddrow', background='#f8fafc')
        self.history_tree.tag_configure('evenrow', background='#ffffff')
        
        # Bind click events for selection
        self.history_tree.bind('<Button-1>', self.on_tree_click)
        
        # Bind mousewheel to treeview
        self.history_tree.bind("<Enter>", lambda e: self.history_tree.bind_all("<MouseWheel>", 
            lambda event: self.history_tree.yview_scroll(int(-1*(event.delta/120)), "units")))
        self.history_tree.bind("<Leave>", lambda e: self.history_tree.unbind_all("<MouseWheel>"))
        
        # Summary at bottom
        summary_frame = tk.Frame(history_frame, bg=self.colors['card'])
        summary_frame.grid(row=2, column=0, columnspan=2, sticky='ew', pady=(10, 0))
        
        self.summary_label = tk.Label(summary_frame,
                                     text="Total: 0 expense(s)",
                                     font=('Segoe UI', 9),
                                     bg=self.colors['card'],
                                     fg=self.colors['muted'])
        self.summary_label.pack(anchor='e')
        
        return history_frame
    
    def on_tree_click(self, event):
        """Handle checkbox clicks in the treeview"""
        region = self.history_tree.identify_region(event.x, event.y)
        if region == "cell":
            column = self.history_tree.identify_column(event.x)
            item = self.history_tree.identify_row(event.y)
            
            if column == "#1":  # Checkbox column
                values = self.history_tree.item(item, 'values')
                expense_id = self.tree_item_to_id.get(item)
                
                if expense_id:
                    if expense_id in self.selected_ids:
                        self.selected_ids.remove(expense_id)
                        # Update checkbox to empty
                        self.history_tree.item(item, values=(
                            "☐", values[1], values[2], values[3], values[4], values[5]
                        ))
                    else:
                        self.selected_ids.add(expense_id)
                        # Update checkbox to checked
                        self.history_tree.item(item, values=(
                            "☑", values[1], values[2], values[3], values[4], values[5]
                        ))
                    
                    # Update button states and selected count
                    self.update_selection_state()
    
    def update_selection_state(self):
        """Update buttons based on selection"""
        selected_count = len(self.selected_ids)
        self.selected_label.config(text=f"{selected_count} selected")
        
        if selected_count == 1:
            self.edit_button.config(state='normal')
            self.delete_button.config(state='normal')
        elif selected_count > 1:
            self.edit_button.config(state='disabled')  # Only allow edit for single selection
            self.delete_button.config(state='normal')
        else:
            self.edit_button.config(state='disabled')
            self.delete_button.config(state='disabled')
    
    def setup_gui(self):
        self.root.title("Monthly Expense Dashboard")
        
        # Set minimum window size
        self.root.minsize(900, 700)
        
        # Set initial window size
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = min(1100, screen_width - 100)
        window_height = min(800, screen_height - 100)
        
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        
        self.root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
        
        # Make window resizable
        self.root.resizable(True, True)
        
        # Configure root grid
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        
        # Create main container with scrollbars
        main_container = ScrollableFrame(self.root)
        main_container.grid(row=0, column=0, sticky="nsew")
        
        # Make scrollable frame expand
        main_container.grid_rowconfigure(0, weight=1)
        main_container.grid_columnconfigure(0, weight=1)
        
        # Get the scrollable inner frame
        content_frame = main_container.scrollable_frame
        
        # Configure content frame to expand
        content_frame.grid_rowconfigure(3, weight=1)
        content_frame.grid_columnconfigure(0, weight=1)
        
        # Create UI sections
        self.create_header(content_frame)
        self.create_input_section(content_frame)
        self.create_average_section(content_frame)
        self.create_history_section(content_frame)
        
        # Configure ttk style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure treeview style
        style.configure("Treeview",
                       background=self.colors['card'],
                       foreground=self.colors['text'],
                       rowheight=25,
                       fieldbackground=self.colors['card'],
                       bordercolor=self.colors['border'],
                       borderwidth=1)
        
        style.configure("Treeview.Heading",
                       background=self.colors['primary'],
                       foreground='white',
                       relief='flat',
                       font=('Segoe UI', 10, 'bold'))
        
        style.map('Treeview.Heading',
                 background=[('active', self.colors['primary']),
                            ('!disabled', self.colors['primary'])])
        
        # Load initial data
        self.refresh_data()
        
        # Bind window resize event to adjust column widths
        self.root.bind('<Configure>', self.on_window_resize)
        
    def on_window_resize(self, event):
        """Adjust column widths when window is resized"""
        try:
            # Update treeview column widths based on available space
            if hasattr(self, 'history_tree'):
                # Get current window width
                window_width = self.root.winfo_width()
                
                # Calculate available width for description column
                total_fixed_width = 50 + 50 + 100 + 80 + 120  # sum of other columns
                description_width = max(150, window_width - total_fixed_width - 100)
                
                # Update description column width
                self.history_tree.column('description', width=description_width)
        except:
            pass
    
    def on_period_change(self, *args):
        self.update_averages()
    
    def add_expense(self):
        try:
            amount_str = self.amount_entry.get().strip()
            description = self.desc_entry.get().strip()
            
            if not amount_str:
                messagebox.showerror("Error", "Amount is required")
                return
                
            try:
                amount = float(amount_str)
            except ValueError:
                messagebox.showerror("Error", "Amount must be a valid number")
                return
            
            if amount <= 0:
                messagebox.showerror("Error", "Amount must be greater than 0")
                return
                
            if not description:
                messagebox.showerror("Error", "Description is required")
                return
                
            self.manager.add_expense(amount, description)
            
            # Clear input fields
            self.amount_entry.delete(0, tk.END)
            self.desc_entry.delete(0, tk.END)
            
            # Refresh data
            self.refresh_data()
            
            # Show success message
            messagebox.showinfo("Success", "Expense added successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def update_averages(self):
        """Update the averages section based on selected period"""
        # Get statistics
        stats = self.manager.get_statistics()
        
        # Update stat cards
        self.total_label.config(text=self.format_rupiah(stats['total']))
        self.count_label.config(text=str(stats['count']))
        self.avg_label.config(text=self.format_rupiah(stats['avg_per_entry']))
        
        # Update breakdown
        period = self.period_var.get()
        averages = self.manager.calculate_average(period)
        
        # Clear previous breakdown
        for widget in self.breakdown_inner_frame.winfo_children():
            widget.destroy()
        
        if not averages:
            tk.Label(self.breakdown_inner_frame, 
                    text="No data available for the selected period",
                    font=('Segoe UI', 9),
                    bg=self.colors['card'],
                    fg=self.colors['muted']).pack(anchor='w', pady=5)
            return
        
        # Add breakdown items
        for avg_data in averages:
            breakdown_item = tk.Frame(self.breakdown_inner_frame, 
                                     bg=self.colors['card'],
                                     padx=10, pady=8)
            breakdown_item.pack(fill='x', pady=2)
            
            # Period
            period_label = tk.Label(breakdown_item,
                                   text=avg_data['period'],
                                   font=('Segoe UI', 9),
                                   bg=self.colors['card'],
                                   fg=self.colors['text'])
            period_label.pack(side='left', anchor='w')
            
            # Average amount
            avg_label = tk.Label(breakdown_item,
                                text=self.format_rupiah(avg_data['average']),
                                font=('Segoe UI', 9, 'bold'),
                                bg=self.colors['card'],
                                fg=self.colors['accent'])
            avg_label.pack(side='right', anchor='e')
    
    def refresh_data(self):
        """Refresh all data in the UI"""
        # Clear selected items
        self.selected_ids.clear()
        self.update_selection_state()
        
        # Clear treeview
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        # Store mapping of tree items to expense IDs
        self.tree_item_to_id = {}
        
        # Load and display data
        history = self.manager.get_history()
        
        for i, expense in enumerate(history, 1):
            timestamp = expense['timestamp']
            date_part = timestamp.split()[0]
            time_part = timestamp.split()[1]
            
            # Format time
            try:
                time_obj = datetime.strptime(time_part, "%H:%M:%S")
                time_formatted = time_obj.strftime("%H:%M")
            except:
                time_formatted = time_part
            
            # Insert into treeview
            item_id = self.history_tree.insert('', 'end', values=(
                "☐",  # Empty checkbox
                i,
                date_part,
                time_formatted,
                self.format_rupiah(expense['amount']),
                expense['description']
            ), tags=('evenrow' if i % 2 == 0 else 'oddrow',))
            
            # Store mapping
            self.tree_item_to_id[item_id] = expense['id']
        
        # Update summary
        self.summary_label.config(text=f"Total: {len(history)} expense(s)")
        
        # Update averages
        self.update_averages()
        
        # Adjust column widths after refresh
        self.on_window_resize(None)
    
    def edit_selected(self):
        """Edit the selected expense"""
        if len(self.selected_ids) != 1:
            messagebox.showwarning("Warning", "Please select exactly one expense to edit")
            return
        
        expense_id = next(iter(self.selected_ids))
        expense = self.manager.get_expense_by_id(expense_id)
        
        if not expense:
            messagebox.showerror("Error", "Expense not found")
            return
        
        # Open edit dialog
        dialog = EditExpenseDialog(self.root, expense['amount'], expense['description'])
        self.root.wait_window(dialog.top)
        
        if dialog.result is not None:
            new_amount, new_description = dialog.result
            if self.manager.edit_expense(expense_id, new_amount, new_description):
                messagebox.showinfo("Success", "Expense updated successfully!")
                self.refresh_data()
            else:
                messagebox.showerror("Error", "Failed to update expense")
    
    def delete_selected(self):
        """Delete selected expenses"""
        if not self.selected_ids:
            messagebox.showwarning("Warning", "Please select at least one expense to delete")
            return
        
        count = len(self.selected_ids)
        confirm = messagebox.askyesno("Confirm Delete", 
                                     f"Delete {count} expense(s)?")
        
        if confirm:
            for expense_id in list(self.selected_ids):
                self.manager.delete_expense(expense_id)
            
            messagebox.showinfo("Success", f"Deleted {count} expense(s)")
            self.refresh_data()
    
    def run(self):
        self.root.mainloop()