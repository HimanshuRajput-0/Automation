from pathlib import Path
from openpyxl import load_workbook

file_path = Path("D:\\COMMVAULT BACKUP\\Himanshu\\Daily Sale Reports\\Dec 26 DSR Data\\PTR SAle Data till 20th Dec 2026.xlsx")

if file_path.exists():
    print("File found!")    
else:
    print("File not found!")

workbook = load_workbook(file_path)
print("Available worksheets:", workbook.sheetnames)

sheet = workbook["Sheet1"]
for row in sheet.iter_rows(min_row=1, max_row=2,values_only=True):
    print(row)