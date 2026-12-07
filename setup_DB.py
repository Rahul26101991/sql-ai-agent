import pyodbc

base_conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=master;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)


with pyodbc.connect(base_conn_str, autocommit=True) as conn:
    cursor = conn.cursor()
    cursor.execute("""
        IF DB_ID('AgentDemoDB') IS NULL
            CREATE DATABASE AgentDemoDB;
    """)


demo_conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=localhost;"
    "DATABASE=AgentDemoDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

with pyodbc.connect(demo_conn_str) as conn:
    cursor = conn.cursor()

    cursor.execute("""
        IF OBJECT_ID('dbo.Customers', 'U') IS NULL
        CREATE TABLE dbo.Customers (
            CustomerID INT IDENTITY(1,1) PRIMARY KEY,
            FullName NVARCHAR(100) NOT NULL,
            City NVARCHAR(50) NOT NULL,
            Segment NVARCHAR(30) NOT NULL
        );
    """)

    cursor.execute("""
        IF OBJECT_ID('dbo.Orders', 'U') IS NULL
        CREATE TABLE dbo.Orders (
            OrderID INT IDENTITY(1,1) PRIMARY KEY,
            CustomerID INT NOT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerID),
            OrderDate DATE NOT NULL,
            TotalAmount DECIMAL(10, 2) NOT NULL,
            Status NVARCHAR(20) NOT NULL
        );
    """)

    cursor.execute("SELECT COUNT(*) FROM dbo.Customers;")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO dbo.Customers (FullName, City, Segment) VALUES (?, ?, ?);",
            [
                ("Aarav Sharma", "Bengaluru", "Enterprise"),
                ("Priya Nair", "Mumbai", "SMB"),
                ("Rohan Verma", "Delhi", "Enterprise"),
                ("Sneha Iyer", "Chennai", "Retail"),
                ("Vikram Singh", "Pune", "SMB"),
            ],
        )

    cursor.execute("SELECT COUNT(*) FROM dbo.Orders;")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO dbo.Orders (CustomerID, OrderDate, TotalAmount, Status) VALUES (?, ?, ?, ?);",
            [
                (1, "2026-11-01", 45000.00, "Completed"),
                (1, "2026-11-15", 32000.00, "Completed"),
                (2, "2026-11-10", 12500.00, "Completed"),
                (3, "2026-11-20", 78000.00, "Completed"),
                (4, "2026-11-25", 5400.00, "Pending"),
                (5, "2026-12-01", 19000.00, "Completed"),
            ],
        )

    conn.commit()
    cursor.execute("SELECT COUNT(*) FROM dbo.Customers;")
    cust_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM dbo.Orders;")
    ord_count = cursor.fetchone()[0]
    print(f"Done! Customers: {cust_count}, Orders: {ord_count}")