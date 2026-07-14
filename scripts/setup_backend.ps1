Param(
    [string]$ProjectRoot = (Get-Location)
)

Set-StrictMode -Version Latest

Write-Output "Creating virtual environment..."
python -m venv "$ProjectRoot\venv"

Write-Output "Activating virtual environment and installing dependencies..."
& "$ProjectRoot\venv\Scripts\Activate.ps1"
pip install -r "$ProjectRoot\requirements.txt"

if (!(Test-Path "$ProjectRoot\.env") -and (Test-Path "$ProjectRoot\.env.example")) {
    Copy-Item "$ProjectRoot\.env.example" "$ProjectRoot\.env"
    Write-Output ".env created from .env.example — please edit it with DB credentials and API keys."
} else {
    Write-Output ".env already exists or .env.example is missing."
}

Write-Output "Backend setup complete. Activate the venv with: & '$ProjectRoot\\venv\\Scripts\\Activate.ps1'"
