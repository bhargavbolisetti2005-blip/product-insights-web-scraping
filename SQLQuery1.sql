USE ProductDB
GO

-- 1. Display All Records
SELECT *
FROM Products;

-- 2. Total Number of Products
SELECT COUNT(*) AS TotalProducts
FROM Products;

-- 3. Top 10 Products by Price
SELECT TOP 10
    ProductName,
    Price_INR,
    Rating
FROM Products
ORDER BY Price_INR DESC;

-- 4. Number of Products per Category
SELECT
    Category,
    COUNT(*) AS ProductCount
FROM Products
GROUP BY Category
ORDER BY ProductCount DESC;

-- 5. Top Rated Products
SELECT TOP 10
    ProductName,
    Rating,
    Price_INR
FROM Products
ORDER BY Rating DESC, Price_INR ASC;

-- 6. Average Product Price
SELECT
    AVG(Price_INR) AS AveragePrice
FROM Products;

-- 7. Average Price and Average Rating per Category
SELECT
    Category,
    AVG(Price_INR) AS AvgPrice,
    AVG(Rating) AS AvgRating
FROM Products
GROUP BY Category
ORDER BY AvgPrice DESC;

-- 8. Hot Picks
-- Based on processor feature-engineering rule:
-- Rating >= 4 AND Price <= Median Price
SELECT
    ProductName,
    Price_INR,
    Rating,
    Category
FROM Products
WHERE Hot_Pick = 1
ORDER BY Rating DESC, Price_INR ASC;

-- 9. Total Estimated Revenue
SELECT
    SUM(Estimated_Revenue) AS TotalEstimatedRevenue
FROM Products;

-- 10. Cheapest and Most Expensive Product
SELECT TOP 1
    ProductName,
    Price_INR
FROM Products
ORDER BY Price_INR ASC;

SELECT TOP 1
    ProductName,
    Price_INR
FROM Products
ORDER BY Price_INR DESC;

-- 11. Products by Price Band
SELECT
    Price_Band,
    COUNT(*) AS ProductCount
FROM Products
GROUP BY Price_Band
ORDER BY ProductCount DESC;

-- 12. Products by Rating Level
SELECT
    Rating_Level,
    COUNT(*) AS ProductCount
FROM Products
GROUP BY Rating_Level
ORDER BY ProductCount DESC;