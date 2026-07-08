# Flask Layered Architecture Template

A simple Flask starter template that I use to begin new web projects.

Instead of creating the same folders and files every time, I can start with this template and focus on building the actual features.

---

## Why I built this

After completing my **ClinicFlow Pro** 5th project, I realized that every Flask application follows almost the same structure.

So I created this template to save time, keep my projects organized, and follow a consistent architecture.

---

## Folder Structure

```text
Flask-Layered-Architecture-Template/

├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── database/
├── models/
├── repositories/
├── routes/
├── services/
├── static/
└── templates/
```

---

## Architecture

This template follows a layered architecture.

```
Routes
   ↓
Services
   ↓
Repositories
   ↓
Database
```

Each layer has a single responsibility, making the project easier to understand, test, and maintain.

---

## How to Use

1. Clone or copy this template.
2. Rename it to your new project.
3. Create your models, routes, services, and repositories.
4. Build the project without changing the overall structure.

---

## Included

* Flask application factory
* Clean project structure
* Template inheritance
* Ready-to-use folders
* Git ignore
* Requirements file

---

## Purpose

This is not a complete application.

It is a reusable starting point for future Flask projects.

Every new project can begin from this template instead of starting from scratch.

---

## Future Improvements

As I build more Flask projects, I'll improve this template with better architecture and best practices.
