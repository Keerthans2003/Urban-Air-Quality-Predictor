# Setup Guide - Urban Air Quality Predictor

This guide will help you set up and run the Urban Air Quality Predictor application on your Windows machine using Visual Studio Code.

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8 or higher** - [Download here](https://www.python.org/downloads/)
- **Node.js 16 or higher** - [Download here](https://nodejs.org/)
- **PostgreSQL 12 or higher** - [Download here](https://www.postgresql.org/download/windows/)
- **Git** - [Download here](https://git-scm.com/download/win)
- **Visual Studio Code** - [Download here](https://code.visualstudio.com/)

## Project Structure

```
urban-air-quality-predictor/
├── backend/              # Flask backend application
├── frontend/             # React frontend application
├── database/             # SQL schema and database files
├── ml/                   # Machine learning models and scripts
├── datasets/             # Sample datasets
├── docs/                 # Documentation
├── requirements.txt      # Python dependencies
├── package.json          # Node.js dependencies
├── .env.example         # Environment variables template
└── README.md            # Project documentation
```

## Step-by-Step Setup

### Step 1: Clone/Download the Project

If you have the project files, navigate to the project directory:
```bash
cd "c:/Users/Keerthan s/OneDrive/Documents/Desktop/Urban Air Quality Predictor"
```

### Step 2: Set Up PostgreSQL Database

1. **Install PostgreSQL** if not already installed
2. **Open pgAdmin** or use the command line to create a database

Using pgAdmin:
- Right-click on "Databases" → Create → Database
- Name: `urban_air_quality`
- Click "Save"

Using command line:
```sql
CREATE DATABASE urban_air_quality;
```

3. **Run the schema script** to create tables:
```bash
psql -U your_username -d urban_air_quality -f database/schema.sql
```

Replace `your_username` with your PostgreSQL username.

### Step 3: Backend Setup

1. **Navigate to the project root**:
```bash
cd "c:/Users/Keerthan s/OneDrive/Documents/Desktop/Urban Air Quality Predictor"
```

2. **Create a Python virtual environment**:
```bash
python -m venv venv
```

3. **Activate the virtual environment**:
```bash
venv\Scripts\activate
```

You should see `(venv)` in your command prompt.

4. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

5. **Create environment variables**:
```bash
copy .env.example .env
```

6. **Edit the .env file** with your configuration:
```env
# Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_NAME=urban_air_quality
DB_USER=your_username
DB_PASSWORD=your_password

# API Keys (optional - the app works with sample data)
OPENWEATHER_API_KEY=your_api_key_here
OPENAQ_API_KEY=your_api_key_here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-change-in-production

# ML Configuration
MODEL_PATH=ml/models
DATA_PATH=datasets

# Server Configuration
BACKEND_PORT=5000
FRONTEND_PORT=3000
```

### Step 4: Train ML Models (Optional)

The application works with sample predictions even without training models. To train ML models:

1. **Navigate to the ml directory**:
```bash
cd ml
```

2. **Run the training script**:
```bash
python train.py
```

This will:
- Load and preprocess the dataset
- Train Linear Regression, Random Forest, and LSTM models
- Compare model performance
- Save the best model

**Note:** LSTM training may take several minutes and requires TensorFlow.

### Step 5: Frontend Setup

1. **Navigate to the frontend directory**:
```bash
cd frontend
```

2. **Install Node.js dependencies**:
```bash
npm install
```

3. **Create environment file** (optional):
```bash
echo "REACT_APP_API_URL=http://localhost:5000" > .env
```

### Step 6: Run the Application

#### Start the Backend Server

1. **Activate the virtual environment** (if not already active):
```bash
cd "c:/Users/Keerthan s/OneDrive/Documents/Desktop/Urban Air Quality Predictor"
venv\Scripts\activate
```

2. **Navigate to the backend directory**:
```bash
cd backend
```

3. **Start the Flask server**:
```bash
python run.py
```

You should see:
```
Starting Urban Air Quality Predictor API in development mode...
Server running on http://localhost:5000
```

The backend will run on `http://localhost:5000`

#### Start the Frontend Server

1. **Open a new terminal/command prompt**

2. **Navigate to the frontend directory**:
```bash
cd "c:/Users/Keerthan s/OneDrive/Documents/Desktop/Urban Air Quality Predictor/frontend"
```

3. **Start the React development server**:
```bash
npm start
```

The frontend will open automatically at `http://localhost:3000`

### Step 7: Access the Application

1. Open your web browser
2. Navigate to `http://localhost:3000`
3. Select a city from the dropdown to view air quality data

## Troubleshooting

### Database Connection Issues

**Problem:** "Could not connect to server"

**Solutions:**
- Ensure PostgreSQL is running
- Check that the database exists: `psql -U your_username -l`
- Verify PostgreSQL credentials in .env file
- Check that PostgreSQL is accepting connections on port 5432

### Python Virtual Environment Issues

**Problem:** "venv\Scripts\activate" not found

**Solutions:**
- Ensure you created the virtual environment: `python -m venv venv`
- Check that you're in the correct directory
- Try using the full path: `python -m venv venv` then `.\venv\Scripts\activate`

### Port Already in Use

**Problem:** "Port 5000 is already in use"

**Solutions:**
- Change the port in .env file: `BACKEND_PORT=5001`
- Kill the process using the port:
  ```bash
  netstat -ano | findstr :5000
  taskkill /PID <PID> /F
  ```

### Module Not Found Errors

**Problem:** "ModuleNotFoundError: No module named 'xxx'"

**Solutions:**
- Ensure virtual environment is activated
- Install dependencies: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)

### Frontend Build Errors

**Problem:** npm install fails

**Solutions:**
- Clear npm cache: `npm cache clean --force`
- Delete node_modules and package-lock.json, then run `npm install` again
- Check Node.js version: `node --version` (should be 16+)

### TensorFlow Installation Issues

**Problem:** TensorFlow installation fails

**Solutions:**
- TensorFlow is optional for basic functionality
- The app works with sample predictions without TensorFlow
- If you need TensorFlow, ensure you have the correct Python version (3.8-3.11)
- Try installing a specific version: `pip install tensorflow==2.13.0`

## Development Tips

### Running in VS Code

1. **Open the project folder** in VS Code
2. **Open integrated terminals**:
   - Terminal 1: Backend (activate venv, run `python backend/run.py`)
   - Terminal 2: Frontend (run `npm start` in frontend directory)
3. **Use VS Code extensions**:
   - Python extension for backend development
   - ESLint and Prettier for frontend code quality
   - GitLens for Git integration

### Debugging

**Backend Debugging:**
- Set `FLASK_DEBUG=True` in .env
- Use VS Code debugger with Python extension
- Add breakpoints in your code

**Frontend Debugging:**
- Use React DevTools browser extension
- Use browser console for errors
- Check Network tab for API calls

### Testing the API

You can test API endpoints using:
- Browser (for GET requests)
- curl command line tool
- Postman or similar API testing tool

Example curl command:
```bash
curl http://localhost:5000/api/aqi/current?city=Delhi
```

## Production Deployment

For production deployment, consider:

1. **Use a production WSGI server** (Gunicorn, uWSGI)
2. **Set up environment variables** securely
3. **Enable HTTPS** with SSL certificates
4. **Implement authentication** for API endpoints
5. **Set up rate limiting** to prevent abuse
6. **Use a production database** with proper backups
7. **Build the React app** for production: `npm run build`
8. **Use a reverse proxy** (Nginx) to serve the frontend
9. **Implement logging and monitoring**
10. **Set up CI/CD pipeline** for automated deployments

## Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Scikit-learn Documentation](https://scikit-learn.org/stable/)
- [TensorFlow Documentation](https://www.tensorflow.org/guide)

## Support

If you encounter issues not covered in this guide:
1. Check the main README.md file
2. Review the API documentation in docs/api_documentation.md
3. Check the logs in the terminal for error messages
4. Ensure all prerequisites are correctly installed

## Next Steps

After successful setup:
1. Explore the dashboard by selecting different cities
2. View historical AQI trends
3. Try the prediction feature
4. Read the About page to learn more about AQI
5. Customize the application by modifying the code

Enjoy using the Urban Air Quality Predictor!
