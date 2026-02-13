# Campus Asset Tracker - Database Schema

## Overview

The database uses SQLite with three main tables to manage users, facilities, and assets across 5 student facilities.

## Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                      FACILITIES TABLE                            │
├─────────────────────────────────────────────────────────────────┤
│ PK  facility_id (INTEGER, AUTO_INCREMENT)                       │
│     facility_name (TEXT, UNIQUE, NOT NULL)                      │
│                                                                  │
│ Contains: Winder St, Kenrol, Hawaii East, Hawaii West, Central  │
└──────────────────────────┬──────────────────────────────────────┘
                           │ (Foreign Key)
                           │ One-to-Many
                           │
┌──────────────────────────▼──────────────────────────────────────┐
│                       ASSETS TABLE                               │
├─────────────────────────────────────────────────────────────────┤
│ PK  asset_id (INTEGER, AUTO_INCREMENT)                          │
│     asset_name (TEXT, NOT NULL)                                 │
│     category (TEXT, NOT NULL)                                   │
│ FK  facility_id (INTEGER, NOT NULL)  ────────────────┐          │
│     status (TEXT, NOT NULL)                          │          │
│                                                      │          │
│ Statuses: active, inactive, maintenance             │          │
│ Categories: Furniture, Appliances, Electronics      │          │
│ Total Records: 55+ items                            │          │
└──────────────────────────────────────────────────────┼──────────┘
                                                       │
┌──────────────────────────────────────────────────────▼──────────┐
│                        USERS TABLE                               │
├─────────────────────────────────────────────────────────────────┤
│ PK  user_id (INTEGER, AUTO_INCREMENT)                           │
│     username (TEXT, UNIQUE, NOT NULL)                           │
│     password_hash (TEXT, NOT NULL)                              │
│     role (TEXT, NOT NULL)                                       │
│                                                                  │
│ Roles: admin, viewer                                            │
│ Default Users:                                                  │
│   - admin / admin123                                            │
│   - viewer / viewer123                                          │
└─────────────────────────────────────────────────────────────────┘
```

## Table Specifications

### Facilities Table

```sql
CREATE TABLE facilities (
    facility_id INTEGER PRIMARY KEY AUTOINCREMENT,
    facility_name TEXT UNIQUE NOT NULL
);
```

| facility_id | facility_name  |
| ----------- | -------------- |
| 1           | Winder St      |
| 2           | Kenrol         |
| 3           | Hawaii East    |
| 4           | Hawaii West    |
| 5           | Hawaii Central |

---

### Assets Table

```sql
CREATE TABLE assets (
    asset_id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_name TEXT NOT NULL,
    category TEXT NOT NULL,
    facility_id INTEGER NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (facility_id) REFERENCES facilities(facility_id)
);
```

**Sample Data (55 total items):**

- **Winder St** (10 items): Desk Chair, Conference Table, Bookshelf, Desk Lamp, Refrigerator, Microwave, Filing Cabinet, Whiteboard, Coffee Maker, Monitor Stand
- **Kenrol** (11 items): Office Chair, Standing Desk, Sofa, Water Cooler, Printer, Scanner, Desk, Trash Can, Document Shredder, Wall Clock, Storage Cabinet
- **Hawaii East** (11 items): Ergonomic Chair, Work Table, Cabinet, Air Purifier, Humidifier, Floor Lamp, Desk Organizer, Paper Shredder, Fan, Monitor, Keyboard & Mouse Set
- **Hawaii West** (11 items): Task Chair, Meeting Table, Lounge Chair, Refrigerator, Freezer, Dishwasher, Coat Rack, Rug, Kettle, Toaster, Magazine Holder
- **Hawaii Central** (12 items): Leather Chair, Executive Desk, Credenza, Copier, Fax Machine, Telephone System, Bookcase, Blinds, Space Heater, Desk Pad, Webcam, Desk Organizer Drawer

**Categories:** Furniture, Appliances, Electronics, Other
**Statuses:** active, inactive, maintenance

---

### Users Table

```sql
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('admin', 'viewer'))
);
```

| user_id | username | role   | password  |
| ------- | -------- | ------ | --------- |
| 1       | admin    | admin  | admin123  |
| 2       | viewer   | viewer | viewer123 |

---

## Key Relationships

1. **Assets → Facilities** (Many-to-One)
   - Each asset belongs to exactly one facility
   - Each facility can have multiple assets
   - Enforced through foreign key constraint

2. **Users** (No relationships)
   - Standalone authentication table
   - Supports role-based access control

## Data Integrity Constraints

- **Primary Keys**: Auto-incrementing integers on all tables
- **Unique Constraints**:
  - `facility_name` (no duplicate facility names)
  - `username` (no duplicate user accounts)
- **Not Null Constraints**: All fields except password_hash (always provided)
- **Check Constraint**: Role must be 'admin' or 'viewer'
- **Foreign Key**: facility_id references facilities.facility_id

## Indexes for Performance

Recommended indexes:

```sql
CREATE INDEX idx_asset_facility ON assets(facility_id);
CREATE INDEX idx_asset_category ON assets(category);
CREATE INDEX idx_asset_status ON assets(status);
CREATE INDEX idx_user_username ON users(username);
```
