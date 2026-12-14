from sqlalchemy import create_engine, text

# CONNECT TO DATABASE

engine = create_engine(
    "sqlite:///data/retail_inventory.db"
)

# TOP 10 PRODUCT FAMILIES

query = text("""
    SELECT
        family,
        SUM(sales) AS total_sales
    FROM retail_sales
    GROUP BY family
    ORDER BY total_sales DESC
    LIMIT 10
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 10 PRODUCT FAMILIES BY SALES ---")

    for row in result:
        print(row)

# TOP 10 STORES BY SALES

query = text("""
    SELECT
        store_nbr,
        city,
        SUM(sales) AS total_sales
    FROM retail_sales
    GROUP BY store_nbr, city
    ORDER BY total_sales DESC
    LIMIT 10
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 10 STORES BY SALES ---")

    for row in result:
        print(row)     

# MONTHLY SALES ANALYSIS

query = text("""
    SELECT
        strftime('%Y-%m', date) AS sales_month,
        SUM(sales) AS total_sales
    FROM retail_sales
    GROUP BY sales_month
    ORDER BY total_sales DESC
    LIMIT 10
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 10 MONTHS BY SALES ---")

    for row in result:
        print(row)

# SALES ANALYSIS BY STORE TYPE

query = text("""
    SELECT
        store_type,
        COUNT(DISTINCT store_nbr) AS total_stores,
        SUM(sales) AS total_sales,
        AVG(sales) AS average_sales
    FROM retail_sales
    GROUP BY store_type
    ORDER BY total_sales DESC
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- SALES BY STORE TYPE ---")

    for row in result:
        print(row)        

# HOLIDAY VS NORMAL DAY SALES

query = text("""
    SELECT
        is_holiday,
        COUNT(*) AS total_records,
        SUM(sales) AS total_sales,
        AVG(sales) AS average_sales
    FROM retail_sales
    GROUP BY is_holiday
    ORDER BY is_holiday
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- HOLIDAY VS NORMAL DAY SALES ---")

    for row in result:
        print(row)        

# PROMOTION IMPACT ANALYSIS

query = text("""
    SELECT
        CASE
            WHEN onpromotion > 0 THEN 'Promotion'
            ELSE 'No Promotion'
        END AS promotion_status,
        COUNT(*) AS total_records,
        SUM(sales) AS total_sales,
        AVG(sales) AS average_sales
    FROM retail_sales
    GROUP BY promotion_status
    ORDER BY average_sales DESC
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- PROMOTION IMPACT ANALYSIS ---")

    for row in result:
        print(row)
# WEEKDAY SALES ANALYSIS

query = text("""
    SELECT
        CASE CAST(strftime('%w', date) AS INTEGER)
            WHEN 0 THEN 'Sunday'
            WHEN 1 THEN 'Monday'
            WHEN 2 THEN 'Tuesday'
            WHEN 3 THEN 'Wednesday'
            WHEN 4 THEN 'Thursday'
            WHEN 5 THEN 'Friday'
            WHEN 6 THEN 'Saturday'
        END AS weekday,
        SUM(sales) AS total_sales,
        AVG(sales) AS average_sales
    FROM retail_sales
    GROUP BY strftime('%w', date)
    ORDER BY CAST(strftime('%w', date) AS INTEGER)
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- WEEKDAY SALES ANALYSIS ---")

    for row in result:
        print(row)    


# TOP 10 STORE AND PRODUCT FAMILY COMBINATIONS

query = text("""
    SELECT
        store_nbr,
        city,
        family,
        SUM(sales) AS total_sales
    FROM retail_sales
    GROUP BY store_nbr, city, family
    ORDER BY total_sales DESC
    LIMIT 10
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 10 STORE AND PRODUCT FAMILY COMBINATIONS ---")

    for row in result:
        print(row)

# YEARLY SALES ANALYSIS

query = text("""
    SELECT
        strftime('%Y', date) AS sales_year,
        SUM(sales) AS total_sales,
        AVG(sales) AS average_sales
    FROM retail_sales
    GROUP BY sales_year
    ORDER BY sales_year
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- YEARLY SALES ANALYSIS ---")

    for row in result:
        print(row) 
# TOP 10 PRODUCT FAMILIES IN EACH STORE

query = text("""
    WITH family_sales AS (
        SELECT
            store_nbr,
            city,
            family,
            SUM(sales) AS total_sales
        FROM retail_sales
        GROUP BY store_nbr, city, family
    ),
    ranked_families AS (
        SELECT
            store_nbr,
            city,
            family,
            total_sales,
            ROW_NUMBER() OVER (
                PARTITION BY store_nbr
                ORDER BY total_sales DESC
            ) AS sales_rank
        FROM family_sales
    )
    SELECT
        store_nbr,
        city,
        family,
        total_sales,
        sales_rank
    FROM ranked_families
    WHERE sales_rank <= 3
    ORDER BY store_nbr, sales_rank
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 3 PRODUCT FAMILIES PER STORE ---")

    for row in result:
        print(row) 

# STORE PERFORMANCE RANKING

query = text("""
    WITH store_sales AS (
        SELECT
            store_nbr,
            city,
            SUM(sales) AS total_sales
        FROM retail_sales
        GROUP BY store_nbr, city
    )
    SELECT
        store_nbr,
        city,
        total_sales,
        RANK() OVER (
            ORDER BY total_sales DESC
        ) AS sales_rank
    FROM store_sales
    ORDER BY sales_rank
    LIMIT 10
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 10 STORE PERFORMANCE RANKING ---")

    for row in result:
        print(row)
# LOWEST 10 PERFORMING STORES

query = text("""
    SELECT
        store_nbr,
        city,
        SUM(sales) AS total_sales
    FROM retail_sales
    GROUP BY store_nbr, city
    ORDER BY total_sales ASC
    LIMIT 10
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- LOWEST 10 PERFORMING STORES ---")

    for row in result:
        print(row)  
 # LOWEST 10 PERFORMING STORES

query = text("""
    SELECT
        store_nbr,
        city,
        SUM(sales) AS total_sales
    FROM retail_sales
    GROUP BY store_nbr, city
    ORDER BY total_sales ASC
    LIMIT 10
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- LOWEST 10 PERFORMING STORES ---")

    for row in result:
        print(row)
# PRODUCT FAMILY SALES BY STORE TYPE

query = text("""
    SELECT
        store_type,
        family,
        ROUND(SUM(sales), 2) AS total_sales
    FROM retail_sales
    GROUP BY store_type, family
    ORDER BY store_type, total_sales DESC
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- PRODUCT FAMILY SALES BY STORE TYPE ---")

    for row in result:
        print(row)
# TOP 5 PRODUCT FAMILIES IN EACH STORE TYPE

query = text("""
    WITH family_sales AS (
        SELECT
            store_type,
            family,
            SUM(sales) AS total_sales
        FROM retail_sales
        GROUP BY store_type, family
    ),
    ranked_families AS (
        SELECT
            store_type,
            family,
            total_sales,
            ROW_NUMBER() OVER (
                PARTITION BY store_type
                ORDER BY total_sales DESC
            ) AS sales_rank
        FROM family_sales
    )
    SELECT
        store_type,
        family,
        ROUND(total_sales, 2) AS total_sales,
        sales_rank
    FROM ranked_families
    WHERE sales_rank <= 5
    ORDER BY store_type, sales_rank
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 5 PRODUCT FAMILIES BY STORE TYPE ---")

    for row in result:
        print(row)   
# MONTHLY SALES TREND BY STORE

query = text("""
    SELECT
        store_nbr,
        city,
        strftime('%Y-%m', date) AS sales_month,
        ROUND(SUM(sales), 2) AS total_sales
    FROM retail_sales
    GROUP BY
        store_nbr,
        city,
        sales_month
    ORDER BY
        store_nbr,
        sales_month
    LIMIT 30
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- MONTHLY SALES TREND BY STORE ---")

    for row in result:
        print(row)  
# AVERAGE MONTHLY SALES BY PRODUCT FAMILY

query = text("""
    WITH monthly_family_sales AS (
        SELECT
            family,
            strftime('%Y-%m', date) AS sales_month,
            SUM(sales) AS monthly_sales
        FROM retail_sales
        GROUP BY family, sales_month
    )
    SELECT
        family,
        ROUND(AVG(monthly_sales), 2) AS avg_monthly_sales
    FROM monthly_family_sales
    GROUP BY family
    ORDER BY avg_monthly_sales DESC
    LIMIT 10
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 10 PRODUCT FAMILIES BY AVERAGE MONTHLY SALES ---")

    for row in result:
        print(row)   
# TOP 5 HIGHEST-SALES MONTHS FOR EACH PRODUCT FAMILY

query = text("""
    WITH monthly_family_sales AS (
        SELECT
            family,
            strftime('%Y-%m', date) AS sales_month,
            SUM(sales) AS monthly_sales
        FROM retail_sales
        GROUP BY family, sales_month
    ),
    ranked_months AS (
        SELECT
            family,
            sales_month,
            ROUND(monthly_sales, 2) AS monthly_sales,
            RANK() OVER (
                PARTITION BY family
                ORDER BY monthly_sales DESC
            ) AS sales_rank
        FROM monthly_family_sales
    )
    SELECT
        family,
        sales_month,
        monthly_sales,
        sales_rank
    FROM ranked_months
    WHERE sales_rank <= 5
    ORDER BY family, sales_rank
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- TOP 5 HIGHEST-SALES MONTHS FOR EACH PRODUCT FAMILY ---")

    for row in result:
        print(row)    
# STORE-WISE MONTHLY SALES GROWTH

query = text("""
    WITH monthly_sales AS (
        SELECT
            store_nbr,
            city,
            strftime('%Y-%m', date) AS sales_month,
            SUM(sales) AS monthly_sales
        FROM retail_sales
        GROUP BY store_nbr, city, sales_month
    ),
    growth_analysis AS (
        SELECT
            store_nbr,
            city,
            sales_month,
            monthly_sales,
            LAG(monthly_sales) OVER (
                PARTITION BY store_nbr
                ORDER BY sales_month
            ) AS previous_month_sales
        FROM monthly_sales
    )
    SELECT
        store_nbr,
        city,
        sales_month,
        ROUND(monthly_sales, 2) AS monthly_sales,
        ROUND(previous_month_sales, 2) AS previous_month_sales,
        ROUND(
            (monthly_sales - previous_month_sales)
            * 100.0 / NULLIF(previous_month_sales, 0),
            2
        ) AS growth_percentage
    FROM growth_analysis
    ORDER BY store_nbr, sales_month
    LIMIT 30
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- STORE-WISE MONTHLY SALES GROWTH ---")

    for row in result:
        print(row)    
# BEST AND WORST SALES MONTHS BY STORE

query = text("""
    WITH monthly_sales AS (
        SELECT
            store_nbr,
            city,
            strftime('%Y-%m', date) AS sales_month,
            SUM(sales) AS monthly_sales
        FROM retail_sales
        GROUP BY store_nbr, city, sales_month
    ),
    ranked_sales AS (
        SELECT
            store_nbr,
            city,
            sales_month,
            ROUND(monthly_sales, 2) AS monthly_sales,

            RANK() OVER (
                PARTITION BY store_nbr
                ORDER BY monthly_sales DESC
            ) AS highest_rank,

            RANK() OVER (
                PARTITION BY store_nbr
                ORDER BY monthly_sales ASC
            ) AS lowest_rank

        FROM monthly_sales
    )
    SELECT
        store_nbr,
        city,
        sales_month,
        monthly_sales,
        highest_rank,
        lowest_rank
    FROM ranked_sales
    WHERE highest_rank = 1 OR lowest_rank = 1
    ORDER BY store_nbr, sales_month
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- BEST AND WORST SALES MONTHS BY STORE ---")

    for row in result:
        print(row) 

# STORE DATA QUALITY ANALYSIS

query = text("""
    WITH monthly_sales AS (
        SELECT
            store_nbr,
            city,
            strftime('%Y-%m', date) AS sales_month,
            SUM(sales) AS monthly_sales
        FROM retail_sales
        GROUP BY store_nbr, city, sales_month
    )
    SELECT
        store_nbr,
        city,
        COUNT(*) AS total_months,
        SUM(
            CASE WHEN monthly_sales = 0 THEN 1 ELSE 0 END
        ) AS zero_sales_months,
        ROUND(
            100.0 * SUM(
                CASE WHEN monthly_sales = 0 THEN 1 ELSE 0 END
            ) / COUNT(*),
            2
        ) AS zero_sales_percentage
    FROM monthly_sales
    GROUP BY store_nbr, city
    ORDER BY zero_sales_months DESC
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- STORE DATA QUALITY ANALYSIS ---")

    for row in result:
        print(row)
# STORE 52 MONTHLY SALES INVESTIGATION

query = text("""
    SELECT
        strftime('%Y-%m', date) AS sales_month,
        ROUND(SUM(sales), 2) AS monthly_sales
    FROM retail_sales
    WHERE store_nbr = 52
    GROUP BY sales_month
    ORDER BY sales_month
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- STORE 52 MONTHLY SALES ---")

    for row in result:
        print(row) 
# FIRST ACTIVE SALES MONTH FOR EACH STORE

query = text("""
    WITH monthly_sales AS (
        SELECT
            store_nbr,
            city,
            strftime('%Y-%m', date) AS sales_month,
            SUM(sales) AS total_sales
        FROM retail_sales
        GROUP BY store_nbr, city, sales_month
    )
    SELECT
        store_nbr,
        city,
        MIN(sales_month) AS first_active_month
    FROM monthly_sales
    WHERE total_sales > 0
    GROUP BY store_nbr, city
    ORDER BY first_active_month
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- FIRST ACTIVE MONTH BY STORE ---")

    for row in result:
        print(row)  
# STORE OPERATIONAL PERIOD ANALYSIS

query = text("""
    WITH monthly_sales AS (
        SELECT
            store_nbr,
            city,
            strftime('%Y-%m', date) AS sales_month,
            SUM(sales) AS total_sales
        FROM retail_sales
        GROUP BY store_nbr, city, sales_month
    )
    SELECT
        store_nbr,
        city,
        MIN(sales_month) AS first_recorded_month,
        MAX(sales_month) AS last_recorded_month,
        COUNT(*) AS total_months,
        SUM(
            CASE WHEN total_sales > 0 THEN 1 ELSE 0 END
        ) AS active_sales_months,
        SUM(
            CASE WHEN total_sales = 0 THEN 1 ELSE 0 END
        ) AS zero_sales_months
    FROM monthly_sales
    GROUP BY store_nbr, city
    ORDER BY active_sales_months ASC
""")

with engine.connect() as connection:
    result = connection.execute(query)

    print("\n--- STORE OPERATIONAL PERIOD ANALYSIS ---")

    for row in result:
        print(row)                     
