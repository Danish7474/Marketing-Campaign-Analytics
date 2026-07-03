"""
====================================================
Project : Marketing Campaign Analytics
File    : setup_database.py
Purpose : Create Database, Create Table and Insert Data
====================================================
"""

import pandas as pd
import mysql.connector
from sqlalchemy import create_engine

# ==========================================
# STEP 1 : MySQL Connection
# ==========================================

HOST = "localhost"
USER = "root"
PASSWORD = "Danish31#"        # Change to your MySQL password
DATABASE = "Marketing_Campaign"

# CSV file path
CSV_FILE = "marketing_campaign_segmented.csv"

try:

    # Connect MySQL Server
    connection = mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD
    )

    cursor = connection.cursor()

    print("✅ Connected to MySQL Server")

    # ==========================================
    # STEP 2 : Create Database
    # ==========================================

    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DATABASE}")
    print("✅ Database Created Successfully")

    cursor.execute(f"USE {DATABASE}")

    # ==========================================
    # STEP 3 : Create Table
    # ==========================================

    create_table_query = """

    CREATE TABLE IF NOT EXISTS marketing_campaign (

        ID INT PRIMARY KEY,

        Year_Birth INT,

        Education VARCHAR(50),

        Marital_Status VARCHAR(50),

        Income FLOAT,

        Kidhome INT,

        Teenhome INT,

        Dt_Customer DATE,

        Recency INT,

        MntWines INT,

        MntFruits INT,

        MntMeatProducts INT,

        MntFishProducts INT,

        MntSweetProducts INT,

        MntGoldProds INT,

        NumDealsPurchases INT,

        NumWebPurchases INT,

        NumCatalogPurchases INT,

        NumStorePurchases INT,

        NumWebVisitsMonth INT,

        AcceptedCmp1 INT,

        AcceptedCmp2 INT,

        AcceptedCmp3 INT,

        AcceptedCmp4 INT,

        AcceptedCmp5 INT,

        Response INT,

        Complain INT,

        Country VARCHAR(50),

        Age INT,

        Customer_Tenure INT,

        Children INT,

        Total_Spend FLOAT,

        Total_Purchases INT,

        Age_Group VARCHAR(30),

        Income_Group VARCHAR(30),

        Spend_Category VARCHAR(30),

        Web_Engagement VARCHAR(30),

        High_Income VARCHAR(5),

        Young_Customer VARCHAR(5),

        Campaign_Responder VARCHAR(5),

        Family_Customer VARCHAR(5),

        High_Web_Engagement VARCHAR(5),

        High_Spender VARCHAR(5)

    )

    """

    cursor.execute(create_table_query)

    print("✅ Table Created Successfully")

    connection.commit()

    cursor.close()
    connection.close()

    # ==========================================
    # STEP 4 : Insert CSV Data
    # ==========================================

    print("Reading CSV File...")

    df = pd.read_csv(CSV_FILE)

    print("Total Records :", len(df))

    engine = create_engine(
        f"mysql+mysqlconnector://{USER}:{PASSWORD}@{HOST}/{DATABASE}"
    )

   # Insert data into MySQL
   # df.to_sql(
   #    name="marketing_campaign",
    #    con=engine,
    #    if_exists="append",
    #    index=False
   # )

   # print("✅ Data Inserted Successfully")

    # ==========================================
    # STEP 5 : Verify Data
    # ==========================================

    verify = pd.read_sql(
        "SELECT COUNT(*) AS Total_Customers FROM marketing_campaign",
        engine
    )

    print("\nDatabase Verification")
    print(verify)

    print("\n🎉 Database Setup Completed Successfully")

except Exception as e:

    print("❌ Error")
    print(e)
    # ==========================================
# FUNCTION TO RUN SQL QUERY
# ==========================================

def run_query(query):
    """
    Execute SQL query and return result as DataFrame
    """
    return pd.read_sql(query, engine)
    
    
    # ==========================================
# QUERY 1 : Total Customers
# ==========================================

def total_customers():

    query = """
    SELECT COUNT(*) AS Total_Customers
    FROM marketing_campaign
    """

    return run_query(query)


# ==========================================
# QUERY 2 : Average Income
# ==========================================

def average_income():

    query = """
    SELECT ROUND(AVG(Income),2) AS Average_Income
    FROM marketing_campaign
    """

    return run_query(query)


# ==========================================
# QUERY 3 : Average Spending
# ==========================================

def average_spending():

    query = """
    SELECT ROUND(AVG(Total_Spend),2) AS Average_Spending
    FROM marketing_campaign
    """

    return run_query(query)


# ==========================================
# QUERY 4 : Average Purchases
# ==========================================

def average_purchases():

    query = """
    SELECT ROUND(AVG(Total_Purchases),2) AS Average_Purchases
    FROM marketing_campaign
    """

    return run_query(query)


# ==========================================
# QUERY 5 : Campaign Response Rate
# ==========================================

def response_rate():

    query = """
    SELECT
    ROUND(AVG(Response)*100,2) AS Response_Rate
    FROM marketing_campaign
    """

    return run_query(query)


# ==========================================
# QUERY 6 : Top 10 Highest Spending Customers
# ==========================================

def top_10_spenders():

    query = """
    SELECT *

    FROM marketing_campaign

    ORDER BY Total_Spend DESC

    LIMIT 10
    """

    return run_query(query)


# ==========================================
# QUERY 7 : Top 10 Highest Income Customers
# ==========================================

def top_10_income():

    query = """
    SELECT *

    FROM marketing_campaign

    ORDER BY Income DESC

    LIMIT 10
    """

    return run_query(query)


# ==========================================
# QUERY 8 : Country-wise Customer Count
# ==========================================

def country_customer_count():

    query = """
    SELECT

    Country,

    COUNT(*) AS Total_Customers

    FROM marketing_campaign

    GROUP BY Country

    ORDER BY Total_Customers DESC
    """

    return run_query(query)


# ==========================================
# QUERY 9 : Country-wise Average Spending
# ==========================================

def country_average_spending():

    query = """
    SELECT

    Country,

    ROUND(AVG(Total_Spend),2) AS Average_Spending

    FROM marketing_campaign

    GROUP BY Country

    ORDER BY Average_Spending DESC
    """

    return run_query(query)


# ==========================================
# QUERY 10 : Country-wise Response Rate
# ==========================================

def country_response_rate():

    query = """
    SELECT

    Country,

    ROUND(AVG(Response)*100,2) AS Response_Rate

    FROM marketing_campaign

    GROUP BY Country

    ORDER BY Response_Rate DESC
    """

    return run_query(query)
# ==========================================
# QUERY 11 : Education-wise Average Spending
# ==========================================

def education_average_spending():

    query = """
    SELECT
        Education,
        ROUND(AVG(Total_Spend),2) AS Average_Spending
    FROM marketing_campaign
    GROUP BY Education
    ORDER BY Average_Spending DESC
    """

    return run_query(query)


# ==========================================
# QUERY 12 : Education-wise Response Rate
# ==========================================

def education_response_rate():

    query = """
    SELECT
        Education,
        ROUND(AVG(Response) * 100,2) AS Response_Rate
    FROM marketing_campaign
    GROUP BY Education
    ORDER BY Response_Rate DESC
    """

    return run_query(query)


# ==========================================
# QUERY 13 : Marital Status-wise Spending
# ==========================================

def marital_status_spending():

    query = """
    SELECT
        Marital_Status,
        ROUND(AVG(Total_Spend),2) AS Average_Spending
    FROM marketing_campaign
    GROUP BY Marital_Status
    ORDER BY Average_Spending DESC
    """

    return run_query(query)


# ==========================================
# QUERY 14 : Age Group-wise Spending
# ==========================================

def age_group_spending():

    query = """
    SELECT
        Age_Group,
        ROUND(AVG(Total_Spend),2) AS Average_Spending
    FROM marketing_campaign
    GROUP BY Age_Group
    ORDER BY Average_Spending DESC
    """

    return run_query(query)


# ==========================================
# QUERY 15 : Income Group-wise Spending
# ==========================================

def income_group_spending():

    query = """
    SELECT
        Income_Group,
        ROUND(AVG(Total_Spend),2) AS Average_Spending
    FROM marketing_campaign
    GROUP BY Income_Group
    ORDER BY Average_Spending DESC
    """

    return run_query(query)


# ==========================================
# QUERY 16 : High Income Customers
# ==========================================

def high_income_customers():

    query = """
    SELECT *
    FROM marketing_campaign
    WHERE High_Income = 'Yes'
    """

    return run_query(query)


# ==========================================
# QUERY 17 : High Spenders
# ==========================================

def high_spenders():

    query = """
    SELECT *
    FROM marketing_campaign
    WHERE High_Spender = 'Yes'
    """

    return run_query(query)


# ==========================================
# QUERY 18 : Young Customers
# ==========================================

def young_customers():

    query = """
    SELECT *
    FROM marketing_campaign
    WHERE Young_Customer = 'Yes'
    """

    return run_query(query)


# ==========================================
# QUERY 19 : Family Customers
# ==========================================

def family_customers():

    query = """
    SELECT *
    FROM marketing_campaign
    WHERE Family_Customer = 'Yes'
    """

    return run_query(query)


# ==========================================
# QUERY 20 : High Web Engagement Customers
# ==========================================

def high_web_engagement():

    query = """
    SELECT *
    FROM marketing_campaign
    WHERE High_Web_Engagement = 'Yes'
    """

    return run_query(query)



# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    print("=" * 60)
    print("MARKETING CAMPAIGN SQL ANALYSIS")
    print("=" * 60)

    print("\n1. Total Customers")
    print(total_customers())

    print("\n2. Average Income")
    print(average_income())

    print("\n3. Average Spending")
    print(average_spending())

    print("\n4. Average Purchases")
    print(average_purchases())

    print("\n5. Response Rate")
    print(response_rate())

    print("\n6. Top 10 Spenders")
    print(top_10_spenders())

    print("\n7. Top 10 Income Customers")
    print(top_10_income())

    print("\n8. Country Customer Count")
    print(country_customer_count())

    print("\n9. Country Average Spending")
    print(country_average_spending())

    print("\n10. Country Response Rate")
    print(country_response_rate())
    
    print("\n11. Education-wise Spending")
    print(education_average_spending())

    print("\n12. Education-wise Response Rate")
    print(education_response_rate())

    print("\n13. Marital Status-wise Spending")
    print(marital_status_spending())

    print("\n14. Age Group-wise Spending")
    print(age_group_spending())

    print("\n15. Income Group-wise Spending")
    print(income_group_spending())

    print("\n16. High Income Customers")
    print(high_income_customers())

    print("\n17. High Spenders")
    print(high_spenders())

    print("\n18. Young Customers")
    print(young_customers())

    print("\n19. Family Customers")
    print(family_customers())

    print("\n20. High Web Engagement Customers")
    print(high_web_engagement())
    