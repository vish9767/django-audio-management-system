# Django Audio Management System - Setup Script
# Run this script in PowerShell to set up the project

Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Cyan
Write-Host "  Django Audio Management System - Setup" -ForegroundColor Green
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Cyan
Write-Host ""

# Check Python installation
Write-Host "[1/7] Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "  ✅ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "  ❌ Python not found. Please install Python 3.8 or higher." -ForegroundColor Red
    exit 1
}

# Create virtual environment
Write-Host "`n[2/7] Creating virtual environment 'myenv'..." -ForegroundColor Yellow
if (Test-Path "myenv") {
    Write-Host "  ⚠️  Virtual environment already exists. Skipping..." -ForegroundColor DarkYellow
} else {
    python -m venv myenv
    Write-Host "  ✅ Virtual environment created" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`n[3/7] Activating virtual environment..." -ForegroundColor Yellow
try {
    & ".\myenv\Scripts\Activate.ps1"
    Write-Host "  ✅ Virtual environment activated" -ForegroundColor Green
} catch {
    Write-Host "  ⚠️  Cannot activate virtual environment." -ForegroundColor DarkYellow
    Write-Host "  If you see an execution policy error, run:" -ForegroundColor DarkYellow
    Write-Host "  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor White
    Write-Host "`n  Then run this script again." -ForegroundColor DarkYellow
    exit 1
}

# Install dependencies
Write-Host "`n[4/7] Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
Write-Host "  ✅ Dependencies installed" -ForegroundColor Green

# Create media directory
Write-Host "`n[5/7] Creating media directory..." -ForegroundColor Yellow
if (!(Test-Path "media")) {
    New-Item -ItemType Directory -Path "media" | Out-Null
    Write-Host "  ✅ Media directory created" -ForegroundColor Green
} else {
    Write-Host "  ⚠️  Media directory already exists. Skipping..." -ForegroundColor DarkYellow
}

# Run migrations
Write-Host "`n[6/7] Setting up database..." -ForegroundColor Yellow
python manage.py makemigrations --noinput
python manage.py migrate --noinput
Write-Host "  ✅ Database setup complete" -ForegroundColor Green

# Create superuser prompt
Write-Host "`n[7/7] Admin user setup..." -ForegroundColor Yellow
$createSuperuser = Read-Host "  Do you want to create an admin user? (y/n)"
if ($createSuperuser -eq "y" -or $createSuperuser -eq "Y") {
    python manage.py createsuperuser
} else {
    Write-Host "  ⏭️  Skipped. You can create an admin user later with: python manage.py createsuperuser" -ForegroundColor DarkYellow
}

# Final message
Write-Host "`n" -NoNewline
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Cyan
Write-Host "  🎉 Setup Complete!" -ForegroundColor Green
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 60) -ForegroundColor Cyan

Write-Host "`n📝 Quick Start:" -ForegroundColor Cyan
Write-Host "  1. Run the development server:" -ForegroundColor White
Write-Host "     python manage.py runserver" -ForegroundColor Gray
Write-Host "`n  2. Open your browser:" -ForegroundColor White
Write-Host "     Homepage:    http://localhost:8000/" -ForegroundColor Gray
Write-Host "     Admin Panel: http://localhost:8000/admin/" -ForegroundColor Gray
Write-Host "     API:         http://localhost:8000/api/" -ForegroundColor Gray
Write-Host "`n  3. Test the API:" -ForegroundColor White
Write-Host "     python test_api.py" -ForegroundColor Gray

Write-Host "`n📚 Documentation:" -ForegroundColor Cyan
Write-Host "  - README.md              (Full documentation)" -ForegroundColor Gray
Write-Host "  - QUICKSTART.md          (Quick start guide)" -ForegroundColor Gray
Write-Host "  - API_DOCUMENTATION.md   (API reference)" -ForegroundColor Gray

Write-Host "`n✨ Features:" -ForegroundColor Cyan
Write-Host "  ✓ User management" -ForegroundColor Gray
Write-Host "  ✓ Audio file upload/download" -ForegroundColor Gray
Write-Host "  ✓ Audio player with controls" -ForegroundColor Gray
Write-Host "  ✓ REST API endpoints" -ForegroundColor Gray
Write-Host "  ✓ Beautiful web interface" -ForegroundColor Gray

Write-Host "`n🚀 Ready to go! Start the server with:" -ForegroundColor Green
Write-Host "   python manage.py runserver`n" -ForegroundColor White
