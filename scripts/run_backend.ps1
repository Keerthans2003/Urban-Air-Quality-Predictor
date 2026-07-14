Param(
    [string]$ProjectRoot = (Get-Location)
)

Write-Output "Activating virtual environment..."
& "$ProjectRoot\venv\Scripts\Activate.ps1"

Write-Output "Starting backend..."
Set-Location -Path "$ProjectRoot\backend"
python run.py
