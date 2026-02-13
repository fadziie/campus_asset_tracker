# Campus Asset Tracker - Wireframes & UI Architecture

## Application Navigation Structure

```
                              ┌─────────────────┐
                              │   LOGIN PAGE    │
                              │ (Public Access) │
                              └────────┬────────┘
                                       │ (Valid Credentials)
                    ───────────────────┼───────────────────
                    │                  │                  │
        ┌───────────▼──────────┐  ┌────▼────────────────┐
        │ ADMIN DASHBOARD      │  │ VIEWER DASHBOARD   │
        │ (Full Permissions)   │  │ (Read-only Access) │
        └───────────┬──────────┘  └────────────────────┘
                    │
        ┌───────────┴──────────────────────┬──────────────┐
        │                                  │              │
   ┌────▼─────┐  ┌──────────┐  ┌──────────▼──┐  ┌───────▼──┐
   │ ASSETS   │  │ INVENTORY│  │ SEARCH      │  │ REPORTS  │
   │ (List)   │  │ (Grouped)│  │ (Real-time) │  │ (Stats)  │
   └────┬─────┘  └──────────┘  └─────────────┘  └──────────┘
        │
        ├──→ Add Asset Form
        ├──→ Edit Asset Form
        └──→ Delete Asset

   ┌──────────────┐
   │ FACILITIES   │ (Admin only)
   │ (Manage)     │
   └────┬─────────┘
        ├──→ Add Facility
        └──→ View by Facility
```

---

## Wireframe: Login Page

```
╔════════════════════════════════════════════════════════════╗
║                  CAMPUS ASSET TRACKER                      ║
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║                                                            ║
║                   Login to Your Account                   ║
║                                                            ║
║  ┌────────────────────────────────────────────────────┐   ║
║  │ Username: [_____________________]                 │   ║
║  └────────────────────────────────────────────────────┘   ║
║                                                            ║
║  ┌────────────────────────────────────────────────────┐   ║
║  │ Password: [_____________________]                 │   ║
║  └────────────────────────────────────────────────────┘   ║
║                                                            ║
║  ┌─────────────────┐           ┌─────────────────┐       ║
║  │   [ Login ]     │           │  [ Register ]   │       ║
║  └─────────────────┘           └─────────────────┘       ║
║                                                            ║
║  ❌ Error Message (if applicable)                         ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
```

---

## Wireframe: Dashboard Page (Admin View)

```
╔════════════════════════════════════════════════════════════╗
║ CAMPUS ASSET TRACKER                                       ║
║ [Dashboard] [Assets] [Inventory] [Search] [Reports] [Logout]
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  Welcome, Admin                                           ║
║                                                            ║
║  ┌─────────────────┐  ┌─────────────────┐               ║
║  │ Manage Assets   │  │ View Inventory  │               ║
║  └─────────────────┘  └─────────────────┘               ║
║                                                            ║
║  ┌─────────────────┐  ┌─────────────────┐               ║
║  │ Search Assets   │  │ View Reports    │               ║
║  └─────────────────┘  └─────────────────┘               ║
║                                                            ║
║  ┌─────────────────┐  ┌─────────────────┐               ║
║  │ Manage Facilities│  │ View by Location│               ║
║  └─────────────────┘  └─────────────────┘               ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
```

---

## Wireframe: Assets List Page

```
╔════════════════════════════════════════════════════════════╗
║ CAMPUS ASSET TRACKER                                       ║
║ [Dashboard] [Assets] [Inventory] [Search] [Reports] [Logout]
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  Campus Assets                     [+ Add Asset] (Admin)  ║
║                                                            ║
║  ┌─────────────────────────────────────────────────────┐  ║
║  │ Asset Name │ Category │ Facility │ Status │ Actions│  ║
║  ├─────────────────────────────────────────────────────┤  ║
║  │ Desk Chair │ Furn...  │ Winder St│ ●Active│ Edit Rx│  ║
║  ├─────────────────────────────────────────────────────┤  ║
║  │ Office Desk│ Furn...  │ Kenrol  │ ●Active│ Edit Rx│  ║
║  ├─────────────────────────────────────────────────────┤  ║
║  │ Microwave  │ Appl...  │ Winder St│ ⚠Maint │ Edit Rx│  ║
║  ├─────────────────────────────────────────────────────┤  ║
║  │ Copier     │ Appl...  │ Hawaii C│ ●Active│ Edit Rx│  ║
║  └─────────────────────────────────────────────────────┘  ║
║                                                            ║
║              < Previous | Page 1 of 5 | Next >           ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
```

---

## Wireframe: Add/Edit Asset Form

```
╔════════════════════════════════════════════════════════════╗
║ CAMPUS ASSET TRACKER                                       ║
║ [Dashboard] [Assets] [Inventory] [Search] [Reports] [Logout]
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  Add New Asset                                             ║
║                                                            ║
║  ┌──────────────────────────────────────────────────────┐ ║
║  │ Asset Name: [_____________________]                │ ║
║  └──────────────────────────────────────────────────────┘ ║
║                                                            ║
║  ┌──────────────────────────────────────────────────────┐ ║
║  │ Category:   [▼ Select Category ____________]         │ ║
║  │             • Furniture                             │ ║
║  │             • Appliances                            │ ║
║  │             • Electronics                           │ ║
║  └──────────────────────────────────────────────────────┘ ║
║                                                            ║
║  ┌──────────────────────────────────────────────────────┐ ║
║  │ Facility:   [▼ Select Facility ____________]         │ ║
║  │             • Winder St                             │ ║
║  │             • Kenrol                                │ ║
║  │             • Hawaii East                           │ ║
║  │             • Hawaii West                           │ ║
║  │             • Hawaii Central                        │ ║
║  └──────────────────────────────────────────────────────┘ ║
║                                                            ║
║  ┌──────────────────────────────────────────────────────┐ ║
║  │ Status:     [▼ Select Status ____________]           │ ║
║  │             • Active                                │ ║
║  │             • Inactive                              │ ║
║  │             • Maintenance                           │ ║
║  └──────────────────────────────────────────────────────┘ ║
║                                                            ║
║  [  Save  ]  [  Cancel  ]                                 ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
```

---

## Wireframe: Search Results Page

```
╔════════════════════════════════════════════════════════════╗
║ CAMPUS ASSET TRACKER                                       ║
║ [Dashboard] [Assets] [Inventory] [Search] [Reports] [Logout]
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  Search Assets                                             ║
║                                                            ║
║  ┌──────────────────────────────────────────────────────┐ ║
║  │ [Search by name, facility, or category] [Search]   │ ║
║  └──────────────────────────────────────────────────────┘ ║
║                                                            ║
║  Search Results for "microwave" (2 found)                 ║
║                                                            ║
║  ┌─────────────────────────────────────────────────────┐  ║
║  │ Asset Name │ Category │ Facility │ Status │ Actions│  ║
║  ├─────────────────────────────────────────────────────┤  ║
║  │ Microwave  │ Appl.    │ Winder St│ ⚠Maint │ Edit Rx│  ║
║  ├─────────────────────────────────────────────────────┤  ║
║  │ Microwave  │ Appl.    │ Kenrol  │ ●Active│ Edit Rx│  ║
║  └─────────────────────────────────────────────────────┘  ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
```

---

## Wireframe: Reports Page

```
╔════════════════════════════════════════════════════════════╗
║ CAMPUS ASSET TRACKER                                       ║
║ [Dashboard] [Assets] [Inventory] [Search] [Reports] [Logout]
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  Asset Reports                                             ║
║                                                            ║
║  ┌──────────────────┐  ┌──────────────────┐               ║
║  │ Total Assets     │  │ By Category      │               ║
║  │                  │  │                  │               ║
║  │       55         │  │ • Furniture: 25  │               ║
║  │                  │  │ • Appliances: 18 │               ║
║  │                  │  │ • Electronics: 12│               ║
║  └──────────────────┘  └──────────────────┘               ║
║                                                            ║
║  ┌──────────────────┐  ┌──────────────────┐               ║
║  │ Status Dist.     │  │ By Facility      │               ║
║  │                  │  │                  │               ║
║  │ • Active: 45     │  │ • Winder St: 10  │               ║
║  │ • Inactive: 6    │  │ • Kenrol: 11     │               ║
║  │ • Maintain: 4    │  │ • Hawaii E: 11   │               ║
║  │                  │  │ • Hawaii W: 11   │               ║
║  │                  │  │ • Hawaii C: 12   │               ║
║  └──────────────────┘  └──────────────────┘               ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
```

---

## Wireframe: Facilities Page

```
╔════════════════════════════════════════════════════════════╗
║ CAMPUS ASSET TRACKER                                       ║
║ [Dashboard] [Assets] [Inventory] [Search] [Reports] [Logout]
╠════════════════════════════════════════════════════════════╣
║                                                            ║
║  Campus Facilities              [+ Add Facility] (Admin)   ║
║                                                            ║
║  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    ║
║  │ Winder St    │  │ Kenrol       │  │ Hawaii East  │    ║
║  │              │  │              │  │              │    ║
║  │ 10 assets    │  │ 11 assets    │  │ 11 assets    │    ║
║  │              │  │              │  │              │    ║
║  │[View Assets] │  │[View Assets] │  │[View Assets] │    ║
║  └──────────────┘  └──────────────┘  └──────────────┘    ║
║                                                            ║
║  ┌──────────────┐  ┌──────────────┐                      ║
║  │ Hawaii West  │  │ Hawaii Central│                      ║
║  │              │  │              │                      ║
║  │ 11 assets    │  │ 12 assets    │                      ║
║  │              │  │              │                      ║
║  │[View Assets] │  │[View Assets] │                      ║
║  └──────────────┘  └──────────────┘                      ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
```

---

## Responsive Design Breakpoints

```
Desktop (1200px+)
├── Full navigation bar
├── Multi-column grids
└── All features visible

Tablet (768px - 1199px)
├── Hamburger menu (optional)
├── 2-column layouts
└── Adjusted padding

Mobile (< 768px)
├── Stacked navigation
├── Single column layouts
├── Touch-friendly buttons
└── Font scaling
```

---

## Key UI/UX Features

1. **Color Scheme**
   - Primary: #0066cc (Blue - Actions)
   - Dark: #2c3e50 (Header/Footer)
   - Success: #28a745 (Add/Active)
   - Danger: #dc3545 (Delete)
   - Warning: #ffc107 (Maintenance)
   - Info: #17a2b8 (Inactive)

2. **Status Badges**
   - Active: Green badge
   - Inactive: Red badge
   - Maintenance: Yellow badge

3. **Data Tables**
   - Hover effect for rows
   - Sortable columns (future enhancement)
   - Responsive scrolling on mobile

4. **Forms**
   - Clear labels
   - Dropdown selects (not free text)
   - Confirmation dialogs for destructive actions
   - Error messages

5. **Navigation**
   - Sticky header
   - Clear menu structure
   - Logout button
   - Role indicator
