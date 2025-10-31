# Livestock Manager

A comprehensive Django-based livestock ownership database system with a modern UI for managing livestock, owners, health records, and breeding information.

## Features

- **Livestock Management**: Full CRUD operations for livestock with detailed tracking
- **Owner Management**: Create and manage owner records with contact information
- **Health Records**: Add health records, vaccinations, and weight tracking for animals
- **Breeding Records**: Create and track breeding history with offspring details
- **Dashboard**: Overview with statistics, recent activities, and upcoming vaccinations
- **Search & Filter**: Advanced filtering for livestock, owners, health, and breeding records
- **Modern UI**: Clean, responsive interface built with Tailwind CSS
- **Admin Panel**: Full database management with advanced CRUD operations

## Tech Stack

- **Backend**: Django 5.2.7
- **Database**: SQLite (development)
- **Frontend**: Django Templates + Tailwind CSS + Font Awesome
- **Python**: 3.11

## How to Run

### On Replit (Recommended)

The application is already configured to run on Replit. Just click the "Run" button!

The server will start automatically at: `https://your-replit-url.replit.app`

### Manual Setup

1. **Install Dependencies**:
   ```bash
   pip install django gunicorn pillow python-dateutil
   ```

2. **Apply Migrations**:
   ```bash
   python manage.py migrate
   ```

3. **Create a Superuser** (Admin Account):
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create your admin account.

4. **Collect Static Files**:
   ```bash
   python manage.py collectstatic --noinput
   ```

5. **Run the Development Server**:
   ```bash
   python manage.py runserver 0.0.0.0:5000
   ```

6. **Access the Application**:
   - Main application: `http://localhost:5000`
   - Admin panel: `http://localhost:5000/admin`

## Default Login

If you haven't created a superuser yet, you can create one using:

```bash
python manage.py createsuperuser
```

Enter your desired username, email, and password when prompted.

## Quick Start Guide

1. **Log in** with username: `admin` and password: `admin`
2. **Explore the Dashboard** to see sample data and statistics
3. **View Livestock** - Browse, search, and filter animals
4. **Add Records**: 
   - Create new livestock from the Livestock page
   - Add health records, vaccinations, and weight tracking from livestock detail pages
   - Record breeding events from the Breeding page
5. **Manage Owners** - Add and view livestock owners
6. **Use Admin Panel** (`/admin/`) for advanced features and full CRUD operations

### Sample Data

The application comes with sample data including:
- 3 owners (John Smith, Sarah Johnson, Michael Brown)
- 8 livestock (cattle, horses, sheep, pig, goat)
- 3 locations (Main Barn, North Pasture, Horse Stable)

### UI Features vs Admin Panel

**Main UI**: Optimized for day-to-day operations
- Create livestock, owners, health records, vaccinations, weight records, breeding records
- View and search all records
- Full edit/delete for livestock and owners
- Dashboard with statistics and alerts

**Admin Panel** (`/admin/`): Advanced management
- Full CRUD operations for all models
- Bulk actions and data import/export
- Relationship management
- Advanced filtering and search

## Application Structure

```
livestock_manager/          # Main Django project
├── livestock/             # Livestock management app
├── owners/                # Owner management app
├── health/                # Health records app
├── breeding/              # Breeding records app
├── templates/             # HTML templates
├── static/                # Static files (CSS, JS, images)
├── media/                 # Uploaded files (photos, documents)
└── db.sqlite3            # SQLite database
```

## Admin Panel

Access the Django admin panel at `/admin/` for advanced management:

- Manage all models with full CRUD operations
- Import/export data
- Advanced filtering and search
- Bulk actions
- View statistics and relationships

## Database Models

- **Owner**: Livestock owners with contact information
- **Location**: Barns, pastures, pens, etc.
- **Livestock**: Individual animals with tracking information
- **OwnershipRecord**: Historical ownership transfers
- **HealthRecord**: Medical history and treatments
- **Vaccination**: Vaccination schedules and records
- **WeightRecord**: Weight tracking over time
- **BreedingRecord**: Breeding events and offspring
- **FeedSchedule**: Feeding schedules and requirements

## Features in Detail

### Livestock Management
- Unique tag identification
- Animal type, breed, gender tracking
- Age calculation
- Current owner and location
- Status tracking (alive, sold, deceased, transferred)
- Photo uploads
- Detailed notes

### Owner Management
- Contact information (email, phone)
- Full address details
- Livestock count tracking
- Ownership history

### Health Tracking
- Multiple record types (checkups, vaccinations, treatments, injuries, illnesses, surgery)
- Veterinarian information
- Cost tracking
- Follow-up scheduling
- Document attachments

### Breeding Management
- Parent tracking (mother/father)
- Breeding dates and expected due dates
- Birth tracking
- Offspring records with health status
- Birth weight recording

## Contributing

This is a personal project, but suggestions and improvements are welcome!

## License

This project is provided as-is for livestock management purposes.

## Support

For issues or questions, please check the documentation or contact your system administrator.
