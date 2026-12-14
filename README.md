# Student Data Manager

A beginner-friendly Python Flask application that stores student data in SQLite and exports all records to CSV and JSON.

## Included attributes (10)
1. Student ID
2. Student Name
3. Age
4. Department
5. Email
6. Phone Number
7. CGPA
8. Study Hours per Day
9. Attendance Percentage
10. Year of Study

## Run locally
1. Install Python 3.
2. Open a terminal in this folder.
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python app.py`
5. Open `http://127.0.0.1:5000` in your browser.

## Access from multiple devices on the same Wi-Fi
1. Run the app on one computer.
2. Find that computer's local IPv4 address (on Windows, run `ipconfig` and look for IPv4 Address).
3. On another device connected to the same Wi-Fi, open `http://COMPUTER-IP:5000` (replace COMPUTER-IP with the address).
4. If Windows Firewall asks, allow Python on private networks.

The SQLite database file `student_data.db` is created automatically in this folder. All devices connect to the same running app and therefore use the same database.

For access from different networks/the public internet, deploy the app to a hosting service and use a hosted database; this local demo is not configured for public internet access.
