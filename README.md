
# Multi-User Application

A role based application with three different user types, each having specific permissions and responsibilities.

## User Roles & Permissions

### 1. Admin
- Has superuser level privileges.
- Can manipulate Managers and Staff.
- Can manage users across multiple companies.
- Has control over the entire application.

### 2. Manager
- Can manipulate Staff belonging to their own company.
- Can create new Staff within their company.
- Cannot create Admins or other Managers.
- Cannot access or manage Staff from other companies.

### 3. Staff
- Has limited access to the application.
- Can perform only assigned tasks.
- Cannot manage other users.
- Cannot access unauthorized company resources.

## Permission Hierarchy

```text
                 ADMIN
                   |
          Application-wide Control
                   |
          +--------+--------+
          |                 |
       MANAGER             STAFF
          |                 |
   Company-level       Task-level
      Control             Access
          |
   Manages Staff
   Within Own Company
```

## Project Purpose

This project is developed for practice purposes to understand and implement:

- Role Based Access Control (RBAC)
- Custom User Models
- Authentication & Authorization
- Company-Based Data Isolation
- Role-Based Permissions

