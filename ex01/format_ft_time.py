import time
from datetime import datetime

seconds = time.time()
formatted_seconds = f"{seconds:,.4f}"
scientific = f"{seconds:.2e}"
date_str = datetime.now().strftime("%b %d %Y")

print(f"Seconds since January 1, 1970: {formatted_seconds} or "
      f"{scientific} in scientific notation")
print(date_str)
