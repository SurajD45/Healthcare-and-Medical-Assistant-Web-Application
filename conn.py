import mysql.connector

# Establish the connection
connection = mysql.connector.connect(
    host="localhost",        # e.g., "localhost"
    user="root",    # e.g., "root"
    password="suraj@123",# Your MySQL password
    database="customer" # Your database name
)

# Create a cursor object
cursor = connection.cursor()

# Print connection status
print("Connected to the database.")

# Function to insert data into the Customers table
def insert_data():
    try:
        query = "INSERT INTO Customers (customer_id, first_name, last_name, age, country) VALUES (%s, %s, %s, %s, %s)"
        values = (6, "John", "Do", 30, "USA")
        cursor.execute(query, values)
        connection.commit()
        print("Data inserted successfully.")
    except mysql.connector.Error as err:
        print(f"Error: {err}")

# Function to update data in the Customers table
def update_data():
    try:
        query = "UPDATE Customers SET age = %s WHERE customer_id = %s"
        values = (31, 1)  # Update age for customer with customer_id = 1
        cursor.execute(query, values)
        connection.commit()
        print("Data updated successfully.")
    except mysql.connector.Error as err:
        print(f"Error: {err}")

# Function to delete data from the Customers table
def delete_data():
    try:
        query = "DELETE FROM Customers WHERE customer_id = %s"
        value = (6,)  # Delete customer with customer_id = 1
        cursor.execute(query, value)
        connection.commit()
        print("Data deleted successfully.")
    except mysql.connector.Error as err:
        print(f"Error: {err}")

# Call functions to perform operations
print("Performing insert operation:")
insert_data()

print("\nPerforming update operation:")
update_data()

print("\nPerforming delete operation:")
delete_data()

# Close the connection
cursor.close()
connection.close()
print("\nConnection closed.")
