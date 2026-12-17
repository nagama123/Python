dbs = {"SalesDB", "HRDB"} 
dbs.add("FinanceDB") 
dbs.update(["AuditDB", "HRDB"]) 
dbs.discard("MissingDB")
print(dbs)