import pandas as pd
import pymysql

# Load the CSV file into a pandas DataFrame
csv_file_path = 'Medicine_Details.csv'
df = pd.read_csv(csv_file_path)

# Rename columns to remove any spaces and match database column names
df.columns = df.columns.str.strip()
df = df.rename(columns={
    'Medicine Name': 'medicine_name',
    'Composition': 'composition',
    'Uses': 'uses',
    'Side_effects': 'side_effects',
    'Image URL': 'image_url',
    'Manufacturer': 'manufacturer',
    'Excellent Review %': 'excellent_review_percent',
    'Average Review %': 'average_review_percent',
    'Poor Review %': 'poor_review_percent'
})

# Connect to the MySQL database
connection = pymysql.connect(
    host='localhost',
    user='root',
    password='suraj@123',
    database='healthcare'
)

cursor = connection.cursor()

# Insert data into the Medicines table
for _, row in df.iterrows():
    insert_query = '''
    INSERT INTO Medicines (medicine_name, composition, uses, side_effects, image_url, 
                           manufacturer, excellent_review_percent, average_review_percent, poor_review_percent) 
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    '''
    cursor.execute(insert_query, (
        row['medicine_name'], 
        row['composition'], 
        row['uses'], 
        row['side_effects'], 
        row['image_url'], 
        row['manufacturer'], 
        row['excellent_review_percent'], 
        row['average_review_percent'], 
        row['poor_review_percent']
    ))

# Commit the transaction
connection.commit()

# Close the connection
cursor.close()
connection.close()

print("Data inserted successfully.")
