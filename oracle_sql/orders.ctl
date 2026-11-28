LOAD DATA
CHARACTERSET AL32UTF8
INFILE 'orders.csv'
INTO TABLE orders APPEND
FIELDS CSV WITH EMBEDDED
TRAILING NULLCOLS
(order_line_id CHAR,order_id CHAR,order_date DATE 'YYYY-MM-DD',product_id CHAR,product_name CHAR,category CHAR,quantity_ordered INTEGER EXTERNAL,unit_price DECIMAL EXTERNAL,line_sales DECIMAL EXTERNAL)
