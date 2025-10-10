# city data generator 
# 🏙️ City Data Generator

## 📝 Description  
The **City Data Generator** is a Python project that uses the `Faker` library to generate realistic fake data (such as citizens, addresses, and other details) and load it into a MySQL database.  

It’s useful for:
- Testing data pipelines and ETL processes  
- Practicing SQL queries on synthetic datasets  
- Simulating real-world data for analytics or demo purposes  

---

## 🚀 Features  
- Generates fake **citizen** data (name, age, email, location, etc.)  
- Saves generated data as a **CSV file**  
- Optionally loads data into a **MySQL database**  
- Uses **environment variables** for configuration  
- Modular and easy to extend  

---

## 🛠️ Technologies Used  
- **Python 3.10+**  
- **Faker** – for generating fake data  
- **MySQL Connector** – for loading data into MySQL  
- **OS** and **dotenv** – for managing configurations  

---

## 📂 Project Structure  
city-data-generator/
│
├── script/
│ ├── gen_citizens.py # Generates fake data
│ ├── load_to_mysql.py # Loads data into MySQL
│ ├── config.py # Database configuration
│
├── data/ # Folder for generated CSV files
├── .env # Environment variables (DB credentials)
├── requirements.txt # Python dependencies
└── README.md




