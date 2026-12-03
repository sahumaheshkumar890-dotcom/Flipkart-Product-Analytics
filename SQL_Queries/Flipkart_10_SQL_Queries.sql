
-- Q1. Category-wise Product Summary
SELECT main_category, COUNT(*) AS total_products,
AVG(retail_price) AS avg_retail_price,
AVG(discounted_price) AS avg_discounted_price,
AVG(product_rating) AS avg_rating
FROM products GROUP BY main_category ORDER BY total_products DESC;

-- Q2. Top 10 Brands by Total Products
SELECT brand_name, COUNT(*) AS total_products,
AVG(product_rating) AS avg_rating,
AVG(discount_percentage) AS avg_discount
FROM products GROUP BY brand_name ORDER BY total_products DESC LIMIT 10;

-- Q3. Stock Status Analysis
SELECT stock_status, COUNT(*) AS total_products
FROM products GROUP BY stock_status;

-- Q4. Top 10 Highest Rated Products
SELECT product_name, brand_name, product_rating, total_reviews
FROM products WHERE product_rating >= 4.5
ORDER BY product_rating DESC, total_reviews DESC LIMIT 10;

-- Q5. Top 10 Highest Discount Products
SELECT product_name, brand_name, retail_price, discounted_price, discount_percentage
FROM products ORDER BY discount_percentage DESC LIMIT 10;

-- Q6. Rating Category Analysis
SELECT rating_category, COUNT(*) AS total_products
FROM products GROUP BY rating_category;

-- Q7. Category-wise Price Analysis
SELECT main_category, MIN(retail_price) AS min_price,
MAX(retail_price) AS max_price, AVG(retail_price) AS avg_price
FROM products GROUP BY main_category;

-- Q8. Seller Performance Analysis
SELECT seller_name, COUNT(*) AS total_products,
AVG(product_rating) AS avg_rating, SUM(total_reviews) AS total_reviews
FROM products GROUP BY seller_name ORDER BY total_products DESC;

-- Q9. Seller-wise Stock Analysis
SELECT seller_name, stock_status, COUNT(*) AS total_products
FROM products GROUP BY seller_name, stock_status ORDER BY seller_name;

-- Q10. Main Category and Sub-Category Analysis
SELECT main_category, sub_category, COUNT(*) AS total_products,
AVG(product_rating) AS avg_rating
FROM products GROUP BY main_category, sub_category ORDER BY total_products DESC;
