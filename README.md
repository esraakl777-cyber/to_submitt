# FitTrack - Gym Management System

This is a gym management system I built for tracking members, classes, payments, and subscriptions. It's got a Flask backend with a MySQL database and a simple web frontend.

## What it does

The system lets you manage:
- Gym members and their profiles
- Membership plans and subscriptions
- Class schedules and bookings
- Payment tracking
- Check-ins
- Workout plans
- Waiting lists for full classes

## Tech Stack

- Backend: Python Flask
- Database: MySQL
- Frontend: HTML, CSS, JavaScript
- Virtual environment for Python dependencies

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd FitTrack
```

### 2. Set up the configuration

Copy the template config file and fill in your database details:

```bash
copy config.ini.template config.ini
```

Edit `config.ini` with your MySQL database credentials.

### 3. Install Python dependencies

Make sure you have Python installed, then create a virtual environment and install requirements:

```bash
python -m venv .venv
.venv\Scripts\activate
cd server
pip install -r requirements.txt
```

### 4. Run the seed script FIRST

This is important - you need to seed the database with initial data before running the app:

```bash
python seed.py
```

This will create all the tables and add some sample data to work with.

### 5. Run the Flask server

After seeding, you can start the application:

```bash
python app.py
```

The server should start running on `http://localhost:5000`

### 6. Run the web app (optional)

If you want to use the web interface:

```bash
cd ..\web-app
pip install -r requirements.txt
python main.py
```

## API Documentation

Check out `server/docs/APIs.md` for details on all the available endpoints.

## Testing

There are some HTTP test files in the `server/tests` folder that you can use to test the API endpoints. You can use VS Code with the REST Client extension or just curl commands.

## Project Structure

- `server/` - Backend Flask application
  - `models/` - Database models
  - `routes/` - API endpoints
  - `services/` - Business logic
  - `config/` - Configuration files
  - `utils/` - Helper functions
- `web-app/` - Frontend web application
- `config.ini` - Database and app configuration

## Notes

- Make sure MySQL is running before you start the app
- The seed script will drop existing tables if they exist, so be careful
- Default admin credentials are set in the seed script
- Check the config files for any settings you might need to change

## Troubleshooting

If you get database connection errors, double check your `config.ini` file has the right credentials.

If you get import errors, make sure you activated the virtual environment and installed all requirements.

## License

Feel free to use this for your own projects or learning.
