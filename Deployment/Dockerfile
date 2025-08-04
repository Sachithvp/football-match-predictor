# Start from an official Python base image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy and install the Python libraries
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy all our application files (app.py and .joblib files)
COPY . .

# Expose the port that Flask will run on
EXPOSE 5000

# The command to run the Flask application
CMD ["flask", "run", "--host=0.0.0.0"]