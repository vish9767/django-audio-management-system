# Audio Management System

A full-stack Django application for managing users and their audio files with REST API endpoints.

## Features

✅ **User Management**
- Create, read, update, and delete users
- Store user details (username, email, name, phone, bio)
- REST API endpoints for user operations

✅ **Audio File Management**
- Upload audio files (mp3, wav, ogg, m4a, flac)
- Play audio files directly in the browser
- Edit audio file metadata and replace files
- Delete audio files
- Automatic file size tracking
- REST API endpoints for audio operations

✅ **Modern Web Interface**
- Beautiful gradient UI design
- Responsive layout
- Real-time upload progress
- Audio player controls
- Modal-based editing

## Technology Stack

- **Backend:** Django 4.2.7
- **API:** Django REST Framework 3.14.0
- **Database:** SQLite (can be changed to PostgreSQL/MySQL)
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Storage:** File system (local media folder)

## Project Structure

```
vishal_test_pro/
├── audio_project/           # Main project directory
│   ├── __init__.py
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   ├── asgi.py
│   └── wsgi.py
├── users/                   # Users app
│   ├── __init__.py
│   ├── models.py           # User and AudioFile models
│   ├── serializers.py      # DRF serializers
│   ├── views.py            # API views and frontend views
│   ├── urls.py             # App URL patterns
│   ├── admin.py            # Django admin configuration
│   └── apps.py
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── index.html          # Users list page
│   └── user_detail.html    # User detail page with audio management
├── media/                   # User-uploaded files (created automatically)
│   └── audio_files/
├── static/                  # Static files (created automatically)
├── manage.py               # Django management script
└── requirements.txt        # Python dependencies
```

## Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Create Virtual Environment

Open PowerShell in the project directory and run:

```powershell
# Create virtual environment named 'myenv'
python -m venv myenv

# Activate the virtual environment
.\myenv\Scripts\Activate.ps1
```

If you get an execution policy error, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 2: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 3: Run Migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

### Step 4: Create Superuser (Optional but Recommended)

```powershell
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 5: Create Media Directory

```powershell
New-Item -ItemType Directory -Force -Path media
```

### Step 6: Run Development Server

```powershell
python manage.py runserver
```

The application will be available at: **http://localhost:8000/**

## Usage

### Web Interface

1. **Homepage** (`http://localhost:8000/`)
   - View all users
   - See audio file counts
   - Click on a user to view details

2. **User Detail Page** (`http://localhost:8000/user/{user_id}/`)
   - View user information
   - Upload new audio files
   - Play audio files
   - Edit audio metadata
   - Delete audio files
   - Download audio files

### Admin Panel

Access the Django admin panel at: **http://localhost:8000/admin/**

- Manage users and audio files
- View detailed information
- Bulk operations

### REST API Endpoints

Base URL: `http://localhost:8000/api/`

#### User Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/users/` | List all users |
| POST | `/api/users/` | Create a new user |
| GET | `/api/users/{id}/` | Get user details |
| PUT/PATCH | `/api/users/{id}/` | Update user |
| DELETE | `/api/users/{id}/` | Delete user |
| GET | `/api/users/{id}/audio_files/` | Get user's audio files |

#### Audio File Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/audio-files/` | List all audio files |
| POST | `/api/audio-files/` | Upload a new audio file |
| GET | `/api/audio-files/{id}/` | Get audio file details |
| PUT/PATCH | `/api/audio-files/{id}/` | Update audio file |
| DELETE | `/api/audio-files/{id}/` | Delete audio file |

### API Examples

#### Create a User (POST /api/users/)

```json
{
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "1234567890",
    "bio": "Music enthusiast"
}
```

#### Upload Audio File (POST /api/audio-files/)

```bash
curl -X POST http://localhost:8000/api/audio-files/ \
  -F "user=1" \
  -F "title=My Song" \
  -F "description=A beautiful melody" \
  -F "audio_file=@path/to/song.mp3"
```

#### Get User Details (GET /api/users/1/)

```bash
curl http://localhost:8000/api/users/1/
```

Response:
```json
{
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "phone": "1234567890",
    "bio": "Music enthusiast",
    "created_at": "2025-11-02T10:30:00Z",
    "updated_at": "2025-11-02T10:30:00Z",
    "audio_files": [
        {
            "id": 1,
            "title": "My Song",
            "description": "A beautiful melody",
            "file_name": "song.mp3",
            "file_size": 3145728,
            "uploaded_at": "2025-11-02T11:00:00Z"
        }
    ],
    "audio_files_count": 1
}
```

## Testing the Application

### Manual Testing

1. **Create a user via API:**
```powershell
Invoke-RestMethod -Uri "http://localhost:8000/api/users/" -Method POST -ContentType "application/json" -Body '{"username":"testuser","email":"test@example.com","first_name":"Test","last_name":"User"}'
```

2. **Visit the homepage** to see the user listed

3. **Click on the user** to go to their detail page

4. **Upload an audio file** using the upload form

5. **Play the audio** using the built-in player

6. **Edit or delete** the audio file

### API Testing with Tools

- **Postman**: Import the API endpoints and test them
- **curl**: Use command-line to test endpoints
- **Django REST Framework Browsable API**: Visit endpoints in browser for interactive testing

## Configuration

### Database

The default configuration uses SQLite. To use PostgreSQL or MySQL, update `DATABASES` in `audio_project/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'your_db_name',
        'USER': 'your_db_user',
        'PASSWORD': 'your_db_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Media Storage

Audio files are stored in the `media/audio_files/` directory. To use cloud storage (AWS S3, etc.), install `django-storages` and configure accordingly.

### Allowed Audio Formats

Currently supported: mp3, wav, ogg, m4a, flac

To add more formats, update the validator in `users/models.py`:

```python
validators=[FileExtensionValidator(allowed_extensions=['mp3', 'wav', 'ogg', 'm4a', 'flac', 'aac'])]
```

## Security Notes

⚠️ **For Development Only**

This configuration is for development purposes. For production:

1. Change `SECRET_KEY` in settings.py
2. Set `DEBUG = False`
3. Configure `ALLOWED_HOSTS`
4. Use a production database
5. Set up proper CORS headers
6. Use HTTPS
7. Configure proper authentication
8. Set up media file serving through a CDN or web server

## Troubleshooting

### Port Already in Use

```powershell
python manage.py runserver 8080
```

### Missing Dependencies

```powershell
pip install --upgrade -r requirements.txt
```

### Database Issues

```powershell
# Delete db.sqlite3 and migrations
Remove-Item db.sqlite3
Remove-Item users\migrations\0*.py

# Recreate
python manage.py makemigrations
python manage.py migrate
```

### Permission Issues with Media Files

Ensure the `media` directory has proper write permissions.

## Future Enhancements

- 🔐 User authentication and authorization
- 🎨 Audio file tagging and categories
- 🔍 Search and filter functionality
- 📊 Audio file analytics
- 🎵 Playlist creation
- 💬 Comments on audio files
- 🌐 Multi-language support
- 📱 Mobile app API
- ☁️ Cloud storage integration
- 🎧 Advanced audio player with waveform visualization

## Support

For issues or questions:
1. Check the Django documentation: https://docs.djangoproject.com/
2. Check Django REST Framework docs: https://www.django-rest-framework.org/
3. Review error messages in the console

## License

This project is created for educational/demonstration purposes.

---

**Happy Coding! 🎵**
