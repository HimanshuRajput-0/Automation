from pathlib import Path

file_path = Path("D:\\COMMVAULT BACKUP\\Himanshu\\Daily Sale Reports\\Dec 26 DSR Data\\PTR SAle Data till 20th Dec 2026.xlsx")

if file_path.exists():
    print("File found!")    
else:
    print("File not found!")

