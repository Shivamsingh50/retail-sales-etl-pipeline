-- Category-wise Sales
SELECT category, SUM(revenue) AS total_sales
FROM sales
GROUP BY category;

-- Top 5 Products
SELECT product_name, SUM(revenue) AS total_revenue
FROM sales
GROUP BY product_name
ORDER BY total_revenue DESC
LIMIT 5;

-- Daily Revenue Trend
SELECT order_date, SUM(revenue) AS daily_sales
FROM sales
GROUP BY order_date
ORDER BY order_date;
