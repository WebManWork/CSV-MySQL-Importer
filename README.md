# CSV → MySQL Importer 🚀

A Python command-line tool that reads a CSV file and automatically imports all data into a MySQL database. It detects column types automatically and can create the table on the fly.

---

## Features

- 📥 Imports CSV data directly into MySQL database
- 🔍 Auto-detects column types — `INT`, `FLOAT`, `VARCHAR`
- 🛠️ Automatically creates table if it does not exist (`--rtable` flag)
- 🔒 Secure database credentials via `.env` file
- ⚠️ Error handling for connection failures and bad data

---

## Tech Stack

- Python 3.x
- MySQL
- `mysql-connector-python` — MySQL connection
- `python-dotenv` — secure credential management
- `csv` — reading CSV files
- `argparse` — command-line interface

---

## Project Structure

```
CSV-IMPORTER/
│
├── core/                  # All main logic files
├── venv/                  # Virtual environment
├── sample.csv             # Sample CSV file for testing
├── main.py                # Entry point — run the tool from here
├── .env                   # Database credentials (never commit this)
└── .gitignore
```

---

## Installation

**1. Clone the repository**
```bash
git clone https://github.com/WebManWork/csv-importer.git
cd csv-importer
```

**2. Create and activate virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install mysql-connector-python python-dotenv
```

**4. Configure `.env` file**

Create a `.env` file in the root folder:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=your_database
```

---

## Usage

### Import CSV into an existing table
```bash
python main.py --file data.csv --table employees
```

### Import CSV and auto-create table if it does not exist
```bash
python main.py --file data.csv --table employees --rtable
```

---

## Flags

| Flag | Required | Description |
|---|---|---|
| `--file` | ✅ Yes | Path to the CSV file |
| `--table` | ✅ Yes | MySQL table name to import data into |
| `--rtable` | ❌ No | Auto-creates table if it does not exist |

---

## Example

**CSV file (`sample.csv`):**
```
customer_id,name,email,city
1,John,john@email.com,Mumbai
2,Mary,mary@email.com,Delhi
3,Raj,raj@email.com,Pune
```

**Run the tool:**
```bash
python main.py --file sample.csv --table product.csv --rtable
```

**Output:**
```
Connected to MySQL successfully
Table 'customers' does not exist — creating automatically...
Table 'customers' created ✅
Importing data...
Import complete! 3 rows inserted successfully ✅
Connection closed
```

---

## Known Limitations

- Duplicate data can be inserted if the tool is run multiple times on the same file
- Only supports `.csv` files — Excel not supported yet
- All VARCHAR columns default to `VARCHAR(255)`

---

## Author

**Ritesh Kumar**

GitHub → [WebManWork](https://github.com/WebManWork)

---

## License

This project is open source and available under the [MIT License](LICENSE).