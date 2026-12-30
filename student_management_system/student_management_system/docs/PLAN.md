# Project Plan: Homat Group of Schools — Student Management and Academic Performance System

## 1. Project idea
A web application for Homat Group of Schools that helps staff keep student records, enter examination scores and review academic performance.

## 2. Users
- Admin: manages student records and views analytics.
- Teacher: views student records and enters examination results.

## 3. Must-have features
1. Admin and teacher login.
2. Add, edit, delete and view student records (admin).
3. Enter examination scores.
4. Calculate grades and show saved results.
5. View basic performance summaries.

## 4. Should-have features
1. Export reports to CSV.
2. Search and filter students.
3. More detailed subject-by-subject analytics.

## 5. Will not do
1. Online payments.
2. SMS or email notifications.
3. A mobile application.

## 6. User stories and acceptance checks
- As an admin, I want to add a student so that the student's details are stored. It works when the new student appears in the student list.
- As a teacher, I want to enter a score so that the result can be reviewed. It works when the saved score appears on the results page with a grade.
- As an admin, I want to view performance averages so that I can review class results. It works when the analytics page shows averages from saved results.

## 7. Main rules
- Student ID must be unique.
- Student name and class cannot be empty.
- Scores must be numbers from 0 to 100.
- A student can have only one score for the same subject, term and academic year.
- Only admins can add, edit or delete student records.

## 8. Database design
- `users`: id, username, password_hash, role.
- `students`: id, student_id, full_name, class_name, email.
- `scores`: id, student_id, subject, term, academic_year, score.

## 9. Pages and routes
- `/login`: sign in.
- `/dashboard`: overview.
- `/students`: student list.
- `/students/add`: add a student.
- `/students/<id>/edit`: edit a student.
- `/students/<id>/delete`: delete a student.
- `/results`: view results.
- `/results/add`: add a result.
- `/analytics`: performance summaries.

## 10. Work plan
- First: create database tables, validation and grade rules.
- Next: build login and student pages.
- Next: build result entry and analytics.
- Last: test the pages, fix errors and prepare the README and presentation.
