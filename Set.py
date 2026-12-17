source_ids = {101, 102, 103, 104} 
target_ids = {102, 103, 105} 
print(sorted(source_ids | target_ids))   # union --?{102,103,105} 
print(sorted(source_ids & target_ids))   # intersection{102, 103} 
print(sorted(source_ids - target_ids))   # source-only {101, 104} 
print(sorted(source_ids ^ target_ids))   # either-only