🗄️ MySQL SQL Dashboard with Streamlit
A simple, interactive web application that connects to a MySQL database,
executes SQL queries, and displays query results in a clean dashboard.
📸 Application Screenshot
<img width="1912" height="811" alt="Screenshot 2026-12-10 125616" src="https://github.com/user-attachments/assets/62186864-966d-481f-9719-6da3aba83e18" />
<img width="1912" height="833" alt="Screenshot 2026-12-10 125632" src="https://github.com/user-attachments/assets/e0f3a53d-2381-4ab9-9b3b-90c824f57c40" />



✨ Features
- Connects to a MySQL database through a Python connection function.
- Accepts SQL queries through a Streamlit input field.
- Executes the entered query and displays the returned data.
- Shows the total number of rows and columns in the result.
- Displays query results in an interactive table.
- Allows query results to be downloaded as a CSV file.
- Includes a custom dark-themed interface using Streamlit CSS.
🛠️ Technologies Used
- Python --- application logic
- Streamlit --- web interface
- MySQL --- relational database
- Pandas --- query result handling and tabular display
- CSS --- custom page styling
📁 Project Structure
mysql-streamlit-dashboard/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
└── assets/
    └── mysql-streamlit-dashboard.webp
Your filenames may differ. Update the run command and project
structure above to match your local project.

⚙️ Installation and Setup
1. Clone the repository
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
2. Create and activate a virtual environment (optional)
python -m venv venv
On Windows:
venv\Scripts\activate
3. Install dependencies
pip install streamlit pandas mysql-connector-python
4. Configure the MySQL connection
Create or update config.py with your MySQL connection details. For
example:
import mysql.connector

def talk():
    return mysql.connector.connect(
        host="localhost",
        user="YOUR_MYSQL_USERNAME",
        password="YOUR_MYSQL_PASSWORD",
        database="YOUR_DATABASE_NAME"
    )
Replace the placeholders with your own database settings. Do not commit
real passwords or other credentials to GitHub. Use environment variables
for sensitive values.
5. Run the application
streamlit run app.py
Streamlit will provide a local URL in the terminal. Open that URL in
your browser.
💡 Example SQL Queries
Try queries such as:
SELECT * FROM deptmaster;
SELECT COUNT(*) FROM deptmaster;
SELECT * FROM deptmaster WHERE DEPTNO = 10;
The table name and columns must exist in your connected database.
📊 How It Works
1. Enter a SQL query in the query input.
2. Click Execute SQL Query.
3. The application connects to MySQL using talk() from config.py.
4. Pandas reads the query result into a DataFrame.
5. Streamlit displays the result table and row/column metrics.
6. Download the displayed result as a CSV file, if needed.
🔒 Security Note
This project is intended for learning and trusted, local database use.
Do not expose it publicly with unrestricted SQL execution. For a
deployed application, use a read-only database account where possible,
validate and restrict queries, and keep credentials in environment
variables or a secrets manager.
👨‍💻 Author
Tuna Santra
- GitHub: TunaSantra63
