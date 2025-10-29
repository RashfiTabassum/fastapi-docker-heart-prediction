# Step 1: Use official Python image
FROM python:3.11-slim

# Step 2: Set working directory in container
WORKDIR /app

# Step 3: Copy requirements.txt first (for faster builds)
COPY requirements.txt .

# Step 4: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy the rest of the code (app + model)
COPY ./app ./app
COPY ./model ./model
COPY ./data ./data

# Step 6: Expose port 8000
EXPOSE 8000 
# tells Docker that container will use port 8000.

# Step 7: Command to run FastAPI with uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
# This command starts the FastAPI application using Uvicorn server,
# binding it to all network interfaces (0.0.0.0) and port 8000.
