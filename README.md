# Campus Lost & Found

## Project Information
- **Student Name:** Aleeha Abrar
- **Student ID:** [Enter your Student ID]
- **Course:** CS470 – Cloud Computing
- **University:** NUTECH

## Project Description
Campus Lost & Found is a cloud-based web application that helps university students report, view, and search for lost and found items.

## Technologies Used
- Python Flask
- HTML/CSS
- AWS EC2
- AWS RDS (MySQL)
- Docker
- AWS IAM

## Main Features
- Report lost items.
- Report found items.
- View submitted item records.
- Search items by name or category.
- Store item information in a MySQL database.

## How to Run the Project

### 1. Clone the repository
```bash
git clone YOUR_REPOSITORY_URL
cd campus-lost-found
```

### 2. Install dependencies
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure database
Create a `.env` file with your database credentials:

```env
DB_HOST=your-rds-endpoint
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_NAME=your-database-name
```

Do not upload the `.env` file to GitHub.

### 4. Build Docker image
```bash
sudo docker build -t campus-lost-found .
```

### 5. Run the application
```bash
sudo docker run -d \
--name campus-lost-found \
--env-file .env \
-p 5000:5000 \
campus-lost-found
```

### 6. Open the application
Visit `http://YOUR_PUBLIC_IP:5000` in your browser.

## Cloud Architecture
- AWS EC2 hosts the application.
- Docker runs the Flask application.
- AWS RDS MySQL stores item records.
- IAM manages AWS access and permissions.

## Security
- Environment variables protect database credentials.
- Security groups control network traffic.
- IAM permissions follow the least-privilege principle.
