import pymysql
import pandas as pd

# Load CSV data
csv_file = 'DiseaseAndSymptoms.csv'
disease_data = pd.read_csv(csv_file)

# Connect to MySQL database
def get_db_connection():
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='suraj@123',  
        db='healthcare'         
    )
    return connection

# Function to insert CSV data into DiseaseSymptoms table
def insert_disease_symptom_data_into_db():
    connection = get_db_connection()
    cursor = connection.cursor()

    # Iterate over each row in the CSV file
    for index, row in disease_data.iterrows():
        disease = row['Disease']
        
        for i in range(2, 18):
            symptom_column = f'Symptom{i}'
            symptom = row[symptom_column]
            
            if pd.notna(symptom):
                sql = """
                INSERT INTO DiseaseSymptoms (disease, symptom)
                VALUES (%s, %s)
                """
                cursor.execute(sql, (disease, symptom))
    
    # Commit the changes and close the connection
    connection.commit()
    connection.close()

# Insert the CSV data into the database
insert_disease_symptom_data_into_db()
