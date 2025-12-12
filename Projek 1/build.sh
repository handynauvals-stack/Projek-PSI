#!/bin/bash
echo "Building Monthly Expense Dashboard..."

# Bersihkan folder build sebelumnya
rm -rf build dist
rm -f MonthlyExpenseDashboard.spec

# Install dependencies
pip install -r requirements.txt

# Build executable dengan PyInstaller
echo ""
echo "Building executable..."
pyinstaller \
    --onefile \
    --windowed \
    --icon=assets/icon.ico \
    --name="MonthlyExpenseDashboard" \
    --add-data="src:src" \
    src/main.py

echo ""
echo "Build complete!"
echo "Executable dapat ditemukan di: dist/MonthlyExpenseDashboard"