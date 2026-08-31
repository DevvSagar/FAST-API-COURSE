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

-- Acsending is default and we can add ASC , DESC
SELECT * FROM products ORDER BY  "Product_Price" DESC;
-- First it will give invetory in descending order and Productprice in ASC by default.
SELECT * FROM products ORDER BY  "Inventory" DESC , "Product_Price";
SELECT * FROM products WHERE id = 1 ORDER BY  "Inventory" DESC , "Product_Price";


-- LIMIT - Cause we cant always query whole DB at once using  - SELECT * FROM products;

SELECT * FROM products LIMIT 5;
SELECT * FROM products WHERE "Product_Price" > 20 LIMIT 5;
SELECT * FROM products ORDER BY  "Inventory" DESC LIMIT 2;

-- OFFSET - Lets say i dont want first 2 results and limit is so i will get - 3,4,5,6,7 

SELECT * FROM products WHERE "Product_Price" > 20 LIMIT 5 OFFSET 2;


-- Inserting DATA using Queries - Single Quote for Value , Double to Inserting on that column if u have used the Capital Letters.

-- And if u want to insert more rows just add , () Start Writing Values

INSERT INTO products (id,"Product_Name","Product_Price","Inventory") VALUES (17,'Tortilla',100,10)
-- here it will return the INSERT 0 1 but we want whole column we can write this : 
INSERT INTO products (id,"Product_Name","Product_Price","Inventory") VALUES (17,'Tortilla',100,10) RETURNING *;
-- Also we can remove * and type what output we exactly want


-- Delete from table

DELETE FROM products WHERE id = 1;
DELETE FROM products WHERE id = 1 RETURNING *;


-- UPDATE

UPDATE products SET "Product_Name" = 'TV One',"Product_Price" = 90000 WHERE id = 10 RETURNING *;