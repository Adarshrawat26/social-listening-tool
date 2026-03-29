# Quick Setup Script
# Run this after activating conda environment: conda activate social_env

Write-Host "=====================================" -ForegroundColor Green
Write-Host "News Dashboard Backend Setup" -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Green
Write-Host ""

# Check if conda env is activated
if ($env:CONDA_DEFAULT_ENV -ne "social_env") {
    Write-Host "ERROR: Conda environment 'social_env' is not activated!" -ForegroundColor Red
    Write-Host "Please run: conda activate social_env" -ForegroundColor Yellow
    exit 1
}

Write-Host "✓ Conda environment 'social_env' is active" -ForegroundColor Green
Write-Host ""

# Install Python dependencies
Write-Host "[1/5] Installing Python dependencies..." -ForegroundColor Cyan
pip install -r requirements.txt --quiet
Write-Host "✓ Dependencies installed" -ForegroundColor Green
Write-Host ""

# Download NLTK data
Write-Host "[2/5] Downloading NLTK data for sentiment analysis..." -ForegroundColor Cyan
python -c "import nltk; nltk.download('brown', quiet=True); nltk.download('punkt', quiet=True)"
Write-Host "✓ NLTK data downloaded" -ForegroundColor Green
Write-Host ""

# Create .env if doesn't exist
Write-Host "[3/5] Setting up environment file..." -ForegroundColor Cyan
if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "✓ .env file created from template" -ForegroundColor Green
    Write-Host "  → Edit .env and add your API keys!" -ForegroundColor Yellow
} else {
    Write-Host "✓ .env file already exists" -ForegroundColor Green
}
Write-Host ""

# Generate secret key
Write-Host "[4/5] Generating Django SECRET_KEY..." -ForegroundColor Cyan
$secretKey = python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
Write-Host "✓ Generated: $secretKey" -ForegroundColor Green
Write-Host "  → Copy this to your .env file!" -ForegroundColor Yellow
Write-Host ""

# Run migrations
Write-Host "[5/5] Setting up database..." -ForegroundColor Cyan
python manage.py makemigrations
python manage.py migrate
Write-Host "✓ Database initialized" -ForegroundColor Green
Write-Host ""

Write-Host "=====================================" -ForegroundColor Green
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "=====================================" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Edit .env and add your API keys" -ForegroundColor White
Write-Host "2. Run: python manage.py runserver" -ForegroundColor White
Write-Host "3. Visit: http://127.0.0.1:8000/news/test/" -ForegroundColor White
Write-Host ""
Write-Host "For Twitter API, you'll need:" -ForegroundColor Yellow
Write-Host "- RapidAPI key from https://rapidapi.com/" -ForegroundColor White
Write-Host ""
