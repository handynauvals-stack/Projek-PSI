import os
import sys

# Tambahkan path src ke sys.path
if getattr(sys, 'frozen', False):
    # Running as executable
    application_path = sys._MEIPASS
    src_path = os.path.join(application_path, 'src')
else:
    # Running as script
    application_path = os.path.dirname(os.path.abspath(__file__))
    src_path = application_path

# Tambahkan src_path ke sys.path
if src_path not in sys.path:
    sys.path.insert(0, src_path)

from dashboard import ExpenseApp

if __name__ == "__main__":
    app = ExpenseApp()
    app.run()