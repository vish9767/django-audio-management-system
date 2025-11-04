# Quick Start Guide

## Setup Commands (Copy & Paste)

### 1. Create and Activate Virtual Environment
```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Setup Database
```powershell
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Admin User
```powershell
python manage.py createsuperuser
```

### 5. Create Media Directory
```powershell
New-Item -ItemType Directory -Force -Path media
```

### 6. Run Server
```powershell
python manage.py runserver
```

### 7. Access Application
- **Homepage:** http://localhost:8000/
- **Admin Panel:** http://localhost:8000/admin/
- **API Root:** http://localhost:8000/api/

## Create Sample Data (Optional)

### Using Django Shell
```powershell
python manage.py shell
```

Then in the shell:
```python
from users.models import User

# Create a sample user
user = User.objects.create(
    username='demo_user',
    email='demo@example.com',
    first_name='Demo',
    last_name='User',
    phone='1234567890',
    bio='This is a demo user account'
)

print(f"Created user: {user.username}")
exit()
```

### Using API (PowerShell)
```powershell
# Create user
$body = @{
    username = "demo_user"
    email = "demo@example.com"
    first_name = "Demo"
    last_name = "User"
    phone = "1234567890"
    bio = "This is a demo user account"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/users/" -Method POST -ContentType "application/json" -Body $body
```

## Quick Test

1. Run the server
2. Open http://localhost:8000/
3. You should see "No Users Found" if fresh install
4. Go to http://localhost:8000/admin/ and login
5. Create a user through the admin panel
6. Refresh homepage to see the user
7. Click on the user to access their audio management page
8. Upload an audio file and test playback

## Common Issues

### Execution Policy Error
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Port 8000 Already in Use
```powershell
python manage.py runserver 8080
```

### Module Not Found Errors
```powershell
pip install --upgrade pip
pip install -r requirements.txt
```
