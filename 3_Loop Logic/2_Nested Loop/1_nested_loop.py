# ! Nested Loop : 
#* -> A nested loop means using one loop inside another loop.
"""
2. Why do we use Nested Loops ?
    - Nested Loops are useful when we need to perform repetitive
      task inside another repetitive task.
    
    - Real World Examples : 
        1. Creating Star Patterns.
        2. Generating multiplication tables.
        3. Working with rows and columns.
        4. Matrix operations.
        5. Comparing elements in two lists.
"""
# !---------------------------------------------------
for i in range(1, 4):          # Outer Loop
    for j in range(1, 4):      # inner Loop
        print(i, j)

        