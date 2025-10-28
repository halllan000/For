# - - - : Row 0
# - - - : Row 1
# - - - : Row 2
import time

start_time = time.time()

for row in range(3):
    for col in range(3):
        print("_", end=" ")
    print()
end_time = time.time()

execution_time = end_time - start_time
print(f"Time elapsed: {execution_time} seconds")