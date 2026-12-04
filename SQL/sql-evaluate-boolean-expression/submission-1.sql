-- Write your query below
SELECT e.left_operand, operator, e.right_operand, (CASE operator WHEN '<' THEN f.value < s.value WHEN '>' THEN f.value > s.value WHEN '=' THEN f.value = s.value END ) AS value
FROM variables f JOIN expressions e ON (f.name = e.left_operand) JOIN variables s ON (s.name = e.right_operand)