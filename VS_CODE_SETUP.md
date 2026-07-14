# How to Run Urban Air Quality Predictor in VS Code

This guide provides step-by-step instructions for running the Urban Air Quality Predictor project in Visual Studio Code.

## Prerequisites

- **VS Code** installed (latest version recommended)
- **Python 3.8+** installed
- **Node.js 16+** installed
- **PostgreSQL** (optional - can use SQLite for development)

## Step 1: Install VS Code Extensions

Install these essential extensions for Python and React development:

1. **Python** by Microsoft
   - Provides IntelliSense, debugging, and code navigation
   - Install from VS Code Extensions marketplace

2. **Pylance** by Microsoft
   - Fast Python language server with type checking

3. **ES7+ React/Redux/React-Native snippets** by dsznajder
   - React code snippets and syntax highlighting

4. **Tailwind CSS IntelliSense** by Tailwind Labs
   - Tailwind CSS class autocompletion

5. **Auto Rename Tag** by Jun Han
   - Automatically renames paired HTML/XML tags

6. **Bracket Pair Colorizer** by CoenraadS
   - Colorizes matching brackets

## Step 2: Open Project in VS Code

1. Open VS Code
2. File → Open Folder
3. Select: `c:/Users/Keerthan s/OneDrive/Documents/Desktop/Urban Air Quality Predictor`

## Step 3: Configure Python Environment

### Option A: Using VS Code Python Extension

1. Press `Ctrl+Shift+P` (Windows) or `Cmd+Shift+P` (Mac)
2. Type: `Python: Select Interpreter`
3. Choose: `Enter interpreter path...`
4. Navigate to: `c:/Users/Keerthan s/OneDrive/Documents/Desktop/Urban Air Quality Predictor/venv/Scripts/python.exe`

### Option B: Create Virtual Environment (if not exists)

Open VS Code terminal:
- Terminal → New Terminal (or `Ctrl+`` `)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Step 4: Configure Environment Variables

1. Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

2. Open `.env` file in VS Code and configure:

```env
# Database Configuration (use SQLite for development)
DATABASE_URL=sqlite:///backend/app_local.db

# API Keys (Get from https://openweathermap.org/api)
OPENWEATHER_API_KEY=your_actual_api_key_here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
SECRET_KEY=dev-secret-key-change-in-production

# Server Configuration
BACKEND_PORT=5000
FRONTEND_PORT=3000
```

## Step 5: Run Backend in VS Code

### Method 1: Using VS Code Terminal

1. Open terminal in VS Code (`Ctrl+`` `)
2. Activate virtual environment:
```bash
venv\Scripts\activate
```

3. Navigate to backend:
```bash
cd backend
```

4. Run the Flask server:
```bash
python run.py
```

The backend will start on `http://localhost:5000`

### Method 2: Using VS Code Debug Configuration

1. Create `.vscode/launch.json` file:
```json
{
    "version": "0.2.0",
    "configurations": [
        {
            "name": "Python: Flask",
            "type": "debugpy",
            "request": "launch",
            "module": "run",
            "cwd": "${workspaceFolder}/backend",
            "env": {
                "FLASK_APP": "run.py",
                "FLASK_ENV": "development",
                "FLASK_DEBUG": "1"
            },
            "args": [],
            "jinja": true,
            "autoStartBrowser": false
        }
    ]
}
```

2. Press `F5` or click Run and Debug button
3. Select "Python: Flask" configuration

### Method 3: Using VS Code Tasks

Create `.vscode/tasks.json`:
```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "Run Backend",
            "type": "shell",
            "command": "venv\\Scripts\\python.exe",
            "args": [
                "backend/run.py"
            ],
            "group": {
                "kind": "build",
                "isDefault": true
            },
            "problemMatcher": [],
            "detail": "Start Flask backend server"
        }
    ]
}
```

Run with: `Ctrl+Shift+B` or Terminal → Run Task

## Step 6: Run Frontend in VS Code

### Method 1: Using VS Code Terminal

1. Open new terminal in VS Code (`Ctrl+Shift+`` `)
2. Navigate to frontend:
```bash
cd frontend
```

3. Install dependencies (first time only):
```bash
npm install
```

4. Start React development server:
```bash
npm start
```

The frontend will start on `http://localhost:3000`

### Method 2: Using VS Code Debug Configuration

Add to `.vscode/launch.json`:
```json
{
    "name": "React: Start",
    "type": "node",
    "request": "launch",
    "cwd": "${workspaceFolder}/frontend",
    "runtimeExecutable": "npm",
    "runtimeArgs": [
        "start"
    ],
    "console": "integratedTerminal",
    "internalConsoleOptions": "neverOpen"
}
```

### Method 3: Using VS Code Tasks

Add to `.vscode/tasks.json`:
```json
{
    "label": "Run Frontend",
    "type": "shell",
    "command": "npm",
    "args": [
        "start"
    ],
    "options": {
        "cwd": "${workspaceFolder}/frontend"
    },
    "problemMatcher": [],
    "detail": "Start React development server"
}
```

## Step 7: Run Both Backend and Frontend Simultaneously

### Using Split Terminals

1. Open VS Code
2. View → Terminal
3. Click the split terminal icon (or `Ctrl+Shift+5`)
4. **Left Terminal** - Backend:
```bash
venv\Scripts\activate
cd backend
python run.py
```

5. **Right Terminal** - Frontend:
```bash
cd frontend
npm start
```

### Using VS Code Tasks (Recommended)

Update `.vscode/tasks.json`:
```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "Run Backend",
            "type": "shell",
            "command": "venv\\Scripts\\python.exe",
            "args": ["backend/run.py"],
            "isBackground": true,
            "problemMatcher": []
        },
        {
            "label": "Run Frontend",
            "type": "shell",
            "command": "npm",
            "args": ["start"],
            "options": {
                "cwd": "${workspaceFolder}/frontend"
            },
            "isBackground": true,
            "problemMatcher": []
        },
        {
            "label": "Run Full Stack",
            "dependsOn": [
                "Run Backend",
                "Run Frontend"
            ],
            "problemMatcher": []
        }
    ]
}
```

Run with: `Ctrl+Shift+B` → Select "Run Full Stack"

## Step 8: Debugging in VS Code

### Debug Backend

1. Set breakpoints in Python files by clicking the left margin
2. Press `F5` with "Python: Flask" configuration selected
3. Use debug controls: Step Over (F10), Step Into (F11), Continue (F5)

### Debug Frontend

1. Open React component files in `frontend/src/`
2. Set breakpoints by clicking the left margin
3. Press `F5` with "React: Start" configuration selected
4. Use Chrome DevTools integration in VS Code

## Step 9: VS Code Workspace Settings

Create `.vscode/settings.json` for project-specific settings:

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/venv/Scripts/python.exe",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
        "source.fixAll.eslint": true
    },
    "files.exclude": {
        "**/__pycache__": true,
        "**/node_modules": true,
        "**/.git": true,
        "**/venv": true
    },
    "search.exclude": {
        "**/node_modules": true,
        "**/venv": true,
        "**/.git": true
    }
}
```

## Step 10: Useful VS Code Shortcuts

- **Toggle Terminal**: `Ctrl+`` ``
- **Split Terminal**: `Ctrl+Shift+5`
- **New Terminal**: `Ctrl+Shift+`` ``
- **Run Task**: `Ctrl+Shift+B`
- **Debug**: `F5`
- **Toggle Sidebar**: `Ctrl+B`
- **Command Palette**: `Ctrl+Shift+P`
- **Quick Open**: `Ctrl+P`
- **Format Document**: `Shift+Alt+F`
- **Save All**: `Ctrl+K S`

## Common Issues and Solutions

### Issue: Python interpreter not found
**Solution**: 
- Press `Ctrl+Shift+P`
- Type "Python: Select Interpreter"
- Select the venv Python executable

### Issue: Port already in use
**Solution**:
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process
taskkill /PID <PID> /F
```

### Issue: Module not found
**Solution**:
```bash
# Ensure venv is activated
venv\Scripts\activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: Frontend not compiling
**Solution**:
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

## Testing the Setup

1. Backend should be running on `http://localhost:5000`
2. Frontend should be running on `http://localhost:3000`
3. Open browser to `http://localhost:3000`
4. Select a city (e.g., Delhi, Bengaluru)
5. Verify AQI and weather data display correctly

## Quick Start Summary

```bash
# 1. Open project in VS Code
# 2. Open terminal (Ctrl+`)

# 3. Setup Python (first time only)
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 4. Setup environment
copy .env.example .env
# Edit .env with your API keys

# 5. Run Backend (Terminal 1)
venv\Scripts\activate
cd backend
python run.py

# 6. Run Frontend (Terminal 2 - Ctrl+Shift+5)
cd frontend
npm install  # first time only
npm start
```

## Additional Resources

- [VS Code Python Documentation](https://code.visualstudio.com/docs/python/python-tutorial)
- [VS Code React Documentation](https://code.visualstudio.com/docs/nodejs/reactjs-tutorial)
- [Flask Debugging in VS Code](https://code.visualstudio.com/docs/python/debugging)
