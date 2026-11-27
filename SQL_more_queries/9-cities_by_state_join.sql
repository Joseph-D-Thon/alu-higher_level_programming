-- Lists all cities in hbtn_0d_usa with their state name
-- Join cities and states
SELECT cities.id, cities.name, states.name FROM cities JOIN states ON cities.state_id = states.id ORDER BY cities.id ASC;
