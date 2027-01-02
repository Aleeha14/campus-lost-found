# Campus Lost & Found

## Student Information
- **Group Members:**
  1. Aleeha Abrar - F24605151
  2. Taba Asghar - F24605134
  3. Uzma Batool - F24605183 
- **Course:** CS470 – Cloud Computing
- **Submitted to:** Lec. Zahida Kausar
- **University:** NUTECH

## Project Description
A Flask-based web application for reporting and searching lost and found items on campus.

## Technologies
- Python Flask
- HTML/CSS
- AWS EC2
- AWS RDS (MySQL)
- Docker

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/Aleeha14/campus-lost-found.git
cd campus-lost-found
```

### 2. Create virtual environment
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure database
Create a `.env` file in the project folder:

```env
DB_HOST= campus-lost-found-db. cxge8gg26ri4.ap-southeast-2.rds.
DB_USER= campusadmin
DB_PASSWORD= campus-2027lost
DB_NAME= lostfound
```

Do not upload `.env` to GitHub.

### 5. Build Docker image
```bash
sudo docker build -t campus-lost-found .
```

### 6. Run Docker container
```bash
sudo docker run -d --name campus-lost-found --env-file .env -p 5000:5000 campus-lost-found
```

### 7. Open application
```text
http://3.107.98.23:5000/
```

## Project Files
- `app.py` – Flask application
- `Dockerfile` – Docker configuration
- `requirements.txt` – Python dependencies
- `templates/` – HTML templates
- `.gitignore` – Excludes unnecessary and sensitive files
