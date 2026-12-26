SHOW tables;   
-- 热身1 每家店的总销量
DESC stores;
DESC sales;

SELECT store_id, SUM(qty) AS total_sales
FROM sales sa 
GROUP BY sa.store_id;






-- 每家店一共卖了多少件。没有销售记录的店也要出现，显示 0。

SELECT
	s.id,
	s.name,
	COALESCE(SUM(sa.qty),0) as total_items
FROM stores s
LEFT JOIN sales sa ON s.id = sa.store_id
GROUP BY s.id, s.name;

	
	

-- 用到的表：stores、sales
-- 输出：门店、总销量
-- 检查：python3 check.py 热身1


