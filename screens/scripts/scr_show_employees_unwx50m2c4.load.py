# Load script — the last expression becomes the grid rows.
# params contains the screen's filter values.
rows = execute("get_dhq_employees", "sql_test_system_17", {})
rows
