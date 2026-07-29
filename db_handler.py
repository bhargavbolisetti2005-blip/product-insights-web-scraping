import pandas as pd
import pyodbc


class DatabaseHandler:

    def __init__(self):
        self.df = None
        self.connection = None
        self.database = "ProductDB"
        self.server = None

    def load_data(self):
        self.df = pd.read_csv("clean_products.csv")
        print("=" * 60)
        print("CLEAN CSV LOADED SUCCESSFULLY")
        print("=" * 60)
        print(f"Total Records : {len(self.df)}")
        print(f"Total Columns : {len(self.df.columns)}")

    def get_server_name(self):
        print("\n" + "=" * 60)
        print("SQL SERVER CONNECTION SETUP")
        print("=" * 60)
        print("\nEnter your SQL Server name:")
        print("Common examples:")
        print("  1. localhost")
        print("  2. .\\SQLEXPRESS")
        print("  3. localhost\\SQLEXPRESS")
        print("  4. YourPCName\\SQLEXPRESS")
        print()

        self.server = input("Server Name: ").strip()

        if not self.server:
            self.server = "localhost"
            print("No input given. Using default: localhost")

    def connect_master(self):
        try:
            connection_string = (
                f"DRIVER={{ODBC Driver 18 for SQL Server}};"
                f"SERVER={self.server};"
                f"DATABASE=master;"
                f"Trusted_Connection=yes;"
                f"TrustServerCertificate=yes;"
            )

            self.connection = pyodbc.connect(
                connection_string,
                autocommit=True
            )

            print(f"Connected to SQL Server ({self.server}) Successfully!")
            return True

        except Exception as e:
            print("\nSQL Server Connection Failed!")
            print("Error:", e)
            print("\nPlease check:")
            print("1. SQL Server is running")
            print("2. Server name is correct")
            print("3. ODBC Driver 18 is installed")
            return False

    def create_database(self):
        try:
            cursor = self.connection.cursor()
            cursor.execute(f"""
                IF DB_ID('{self.database}') IS NULL
                BEGIN
                    CREATE DATABASE [{self.database}]
                END
            """)
            cursor.close()
            print("ProductDB Database Ready!")
        except Exception as e:
            print("Error creating database:")
            print(e)

    def connect_database(self):
        try:
            if self.connection:
                self.connection.close()

            connection_string = (
                f"DRIVER={{ODBC Driver 18 for SQL Server}};"
                f"SERVER={self.server};"
                f"DATABASE={self.database};"
                f"Trusted_Connection=yes;"
                f"TrustServerCertificate=yes;"
            )

            self.connection = pyodbc.connect(connection_string)
            print(f"Connected to {self.database} Successfully!")
            return True

        except Exception as e:
            print("ProductDB Connection Failed:")
            print(e)
            return False

    def create_table(self):
        try:
            cursor = self.connection.cursor()

            cursor.execute("""
                IF OBJECT_ID('dbo.Products', 'U') IS NOT NULL
                    DROP TABLE dbo.Products
            """)

            cursor.execute("""
                CREATE TABLE Products
                (
                    ProductID VARCHAR(1000) NOT NULL PRIMARY KEY,
                    ProductName VARCHAR(1000) NOT NULL,
                    Category VARCHAR(500),
                    Price_GBP DECIMAL(10,2),
                    Discount DECIMAL(10,2),
                    Rating DECIMAL(3,1),
                    NumberOfReviews INT,
                    Availability VARCHAR(100),
                    ProductURL VARCHAR(1000),
                    Price_INR DECIMAL(12,2),
                    Final_Price_INR DECIMAL(12,2),
                    Price_Band VARCHAR(20),
                    Rating_Level VARCHAR(20),
                    Price_Normalized DECIMAL(10,4),
                    Hot_Pick BIT,
                    Average_Score DECIMAL(10,2),
                    Estimated_Revenue DECIMAL(15,2),
                    Total_Estimated_Revenue DECIMAL(15,2)
                )
            """)

            self.connection.commit()
            cursor.close()
            print("Products Table Ready!")

        except Exception as e:
            print("Error creating Products table:")
            print(e)

    def insert_data(self):
        try:
            cursor = self.connection.cursor()

            insert_query = """
                INSERT INTO Products
                (
                    ProductID, ProductName, Category, Price_GBP, Discount,
                    Rating, NumberOfReviews, Availability, ProductURL,
                    Price_INR, Final_Price_INR, Price_Band, Rating_Level,
                    Price_Normalized, Hot_Pick, Average_Score,
                    Estimated_Revenue, Total_Estimated_Revenue
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """

            records = []

            for _, row in self.df.iterrows():
                records.append((
                    str(row["Product ID"]),
                    str(row["Product Name"]),
                    str(row["Category"]),
                    float(row["Price"]),
                    float(row["Discount"]),
                    float(row["Rating"]),
                    int(row["Number of Reviews"]),
                    str(row["Availability"]),
                    str(row["Product URL"]),
                    float(row["Price_INR"]),
                    float(row["Final_Price_INR"]),
                    str(row["Price_Band"]),
                    str(row["Rating_Level"]),
                    float(row["Price_Normalized"]),
                    int(row["Hot_Pick"]),
                    float(row["Average_Score"]),
                    float(row["Estimated_Revenue"]),
                    float(row["Total_Estimated_Revenue"])
                ))

            cursor.fast_executemany = True
            cursor.executemany(insert_query, records)
            self.connection.commit()
            cursor.close()

            print(f"Successfully inserted {len(records)} records into Products table!")

        except Exception as e:
            print("Error inserting data:")
            print(e)

    def run_business_queries(self):
        print("\n" + "=" * 60)
        print("SQL BUSINESS QUERIES")
        print("=" * 60)

        try:
            cursor = self.connection.cursor()

            print("\n1. Total Products:")
            cursor.execute("SELECT COUNT(*) FROM Products")
            print(cursor.fetchone()[0])

            print("\n2. Top 10 Products by Price_INR:")
            cursor.execute("""
                SELECT TOP 10 ProductName, Price_INR, Rating
                FROM Products
                ORDER BY Price_INR DESC
            """)
            for row in cursor.fetchall():
                print(row)

            print("\n3. Number of Products per Category:")
            cursor.execute("""
                SELECT Category, COUNT(*) AS ProductCount
                FROM Products
                GROUP BY Category
                ORDER BY ProductCount DESC
            """)
            for row in cursor.fetchall():
                print(row)

            print("\n4. Top Rated Products:")
            cursor.execute("""
                SELECT TOP 10 ProductName, Rating, Price_INR
                FROM Products
                ORDER BY Rating DESC, Price_INR ASC
            """)
            for row in cursor.fetchall():
                print(row)

            print("\n5. Average Product Price:")
            cursor.execute("SELECT AVG(Price_INR) FROM Products")
            average_price = cursor.fetchone()[0]
            print(f"Average Price : ₹{average_price:,.2f}")

            print("\n6. Hot Picks:")
            cursor.execute("""
                SELECT ProductName, Price_INR, Rating, Category
                FROM Products
                WHERE Hot_Pick = 1
                ORDER BY Rating DESC, Price_INR ASC
            """)
            hot_picks = cursor.fetchall()
            for row in hot_picks[:10]:
                print(row)
            print(f"\nTotal Hot Picks : {len(hot_picks)}")

            print("\n7. Total Estimated Revenue:")
            cursor.execute("SELECT SUM(Estimated_Revenue) FROM Products")
            revenue = cursor.fetchone()[0]
            print(f"Total Estimated Revenue : ₹{revenue:,.2f}")

            cursor.close()

        except Exception as e:
            print("Error running SQL queries:")
            print(e)

    def close_connection(self):
        if self.connection:
            self.connection.close()
            print("\nDatabase connection closed.")

    def run(self):
        self.load_data()
        self.get_server_name()

        if not self.connect_master():
            return

        self.create_database()

        if not self.connect_database():
            return

        self.create_table()
        self.insert_data()
        self.run_business_queries()
        self.close_connection()


if __name__ == "__main__":
    db = DatabaseHandler()
    db.run()