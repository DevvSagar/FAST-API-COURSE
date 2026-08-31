-- The Query i am writing here is perfomed locally using pgadmin 4 and purpose is to learn sql queries for future db queries and connectivity

-- Capital and Small Dosent Matter at all but for Reading purpose its good.

SELECT * FROM products;
SELECT id FROM products;
SELECT id AS products_id , "is_Sale" AS on_sale FROM products;
SELECT id,"Product_Name","Product_Price" FROM products WHERE id = 10;
SELECT * FROM products WHERE "Inventory" > 10 AND "Product_Price" > 10;
SELECT * FROM products WHERE "Product_Price" > 100 OR "Product_Price" < 20;
SELECT * FROM products WHERE id = 1 OR id = 2 OR id = 3 -- there is a better way using IN
SELECT * FROM products WHERE id IN (1,2,3)
SELECT * FROM products WHERE "Product_Name" LIKE 'TV%'; -- Any String after TV means we want TV at starting String
SELECT * FROM products WHERE "Product_Name" LIKE '%TV'; -- Any String can with but end with that thing 
SELECT * FROM products WHERE "Product_Name" NOT LIKE '%TV'; -- anything which do not end with TV
SELECT * FROM products WHERE "Product_Name"  LIKE '%TV%'; -- anything which do not end with TV

-- Order and Result -- LIMIT and OFFSET