-- Building AI Agents on Databricks (January 2027 edition)
-- 10.3 SQL functions as tools
-- As printed in the book. See ERRATA.md for corrections.

SELECT * FROM handbook.support_tools.get_order_status('4417');
SELECT * FROM handbook.support_tools.get_order_status('9999');   -- expect no rows
