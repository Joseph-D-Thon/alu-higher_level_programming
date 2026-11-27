-- Lists all the cities of California in hbtn_0d_usa
-- Select cities where state is California using subquery
SELECT id, name FROM cities WHERE state_id = (SELECT id FROM states WHERE name = 'California') ORDER BY id ASC;
