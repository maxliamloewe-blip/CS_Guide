# 04. Break & Continue

for i in range(1,11):
  if i == 3:
    continue
  print(i)
  if i == 6:
    break

# While continue skips a sequence, break breaks out of a sequence ( Line 3 - 8 ).

# Positioning is key, for instance if continue were to come after the print() statement, nothing would change ( Line 4 & 5 ).
