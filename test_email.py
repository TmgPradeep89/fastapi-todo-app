# test_email.py
from app.tasks.background import send_email

# Call directly
send_email("user@example.com", "Test background task")
