# Livestock Manager

## Overview

Livestock Manager is a comprehensive Django-based web application for managing livestock ownership, health records, breeding information, and owner details. The system provides full CRUD (Create, Read, Update, Delete) operations for livestock animals, owners, health records, and breeding records with a modern, responsive UI built using Tailwind CSS.

The application is designed for livestock farm management, enabling users to track animals throughout their lifecycle, maintain health and vaccination records, monitor breeding activities, and manage ownership transfers.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Framework
- **Django 5.2.7**: Modern Python web framework following the MTV (Model-Template-View) pattern
- **SQLite Database**: Lightweight relational database for development (can be replaced with PostgreSQL for production)
- **Gunicorn**: WSGI HTTP server for production deployment

### Application Structure
The system uses Django's modular app architecture with four main applications:

1. **livestock**: Core module managing animal records, ownership history, and feed schedules
2. **owners**: Manages owner/farmer information and location/facility data
3. **health**: Tracks health records, vaccinations, and weight measurements
4. **breeding**: Handles breeding records and offspring tracking

### Data Models and Relationships

**Livestock Model** (Central entity):
- Foreign key to Owner (current_owner) with PROTECT delete behavior to prevent orphaned animals
- Optional foreign keys to Location, mother, and father livestock for lineage tracking
- Status field for lifecycle management (alive, sold, deceased, transferred)
- Computed properties for age calculation

**Owner Model**:
- Email uniqueness constraint for primary identification
- Soft-delete pattern with is_active flag
- Computed property for livestock count aggregation

**Health Records**:
- Multiple related models: HealthRecord, Vaccination, WeightRecord
- All cascade delete with parent livestock to maintain referential integrity
- File upload support for medical attachments

**Breeding Records**:
- Parent-offspring relationship tracking with mother/father foreign keys
- Status workflow (planned → in_progress → successful/failed/aborted)
- Inline Offspring model for birth details

### Frontend Architecture
- **Django Templates**: Server-side HTML rendering with template inheritance
- **Tailwind CSS**: Utility-first CSS framework via CDN for responsive design
- **Font Awesome**: Icon library for visual enhancements
- **No JavaScript framework**: Minimal client-side JavaScript, primarily form-based interactions

### URL Routing Pattern
Function-based views with decorator-based authentication using `@login_required`. URL patterns organized by feature:
- Dashboard: Root path for overview statistics
- Livestock: CRUD operations with detail view showing related records
- Owners: List, detail, create, and edit operations
- Health: Record creation tied to specific livestock
- Breeding: Cross-animal relationship tracking

### Authentication & Authorization
- Django's built-in authentication system
- Login required for all views via decorator
- Admin panel with superuser access for advanced management
- Default credentials: admin/admin (development only)

### Admin Panel Customization
Extensive admin interface customizations:
- Custom list displays with computed fields
- Search and filter configurations
- Inline editing for related records (offspring, ownership history)
- Autocomplete fields for foreign key relationships
- Fieldset groupings with collapsible sections

### Static Files Management
- Static files collected via `collectstatic` command
- Admin static files served from Django contrib
- Custom CSS and media uploads to designated directories

### Migration Strategy
Django ORM migrations with initial migration timestamps (2025-10-31). All apps have standard auto-increment BigAutoField primary keys.

## External Dependencies

### Python Packages
- **Django 5.2.7**: Web framework
- **gunicorn**: Production WSGI server
- **Pillow**: Image processing for livestock photos
- **python-dateutil**: Enhanced date handling utilities

### CDN Resources
- **Tailwind CSS**: `https://cdn.tailwindcss.com` for styling
- **Font Awesome 6.4.0**: Icon library from cdnjs.cloudflare.com

### Database
- **SQLite**: Default development database (file-based at `db.sqlite3`)
- Architecture supports migration to PostgreSQL for production via Django database backend configuration

### Media Storage
- Local filesystem storage for uploaded files:
  - `livestock_photos/`: Animal images
  - `health_records/`: Medical documents and attachments
- Storage path configurable via Django MEDIA_ROOT setting

### Deployment Platform
- **Replit**: Primary deployment platform with automatic server startup
- Configuration assumes Replit environment with wildcard ALLOWED_HOSTS

### Development Tools
- **manage.py**: Django management commands entry point
- Sample data creation script for demonstration purposes
- Custom management command: `create_sample_data` for populating test data