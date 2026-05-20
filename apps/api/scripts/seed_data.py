"""Seed database with initial data."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from datetime import datetime, date
from src.db import SessionLocal
from src.models import User, Role, UserRole, Student, Staff
from src.core.security import hash_password

db = SessionLocal()


def seed_roles():
    """Seed roles."""
    roles = [
        {"code": "REG", "name": "Registrar", "description": "Full administrative control"},
        {"code": "DREG", "name": "Deputy Registrar", "description": "Deputy administrative authority"},
        {"code": "SEC", "name": "Confidential Secretary", "description": "Document preparation and correspondence"},
        {"code": "ADM", "name": "Admissions Officer", "description": "Student admissions management"},
        {"code": "EXR", "name": "Exams & Records Officer", "description": "Examinations and academic records"},
        {"code": "HR", "name": "HR Officer", "description": "Human resources management"},
        {"code": "DPT", "name": "Departmental Officer", "description": "Department-level operations"},
        {"code": "ICT", "name": "ICT Admin", "description": "System administration"},
        {"code": "STU", "name": "Student", "description": "Student portal access"},
        {"code": "EXT", "name": "External Verifier", "description": "Public verification access"},
    ]
    
    for role_data in roles:
        existing = db.query(Role).filter(Role.code == role_data["code"]).first()
        if not existing:
            role = Role(
                code=role_data["code"],
                name=role_data["name"],
                description=role_data["description"],
            )
            db.add(role)
    
    db.commit()
    print("✓ Roles seeded")


def seed_users():
    """Seed users."""
    password_hash = hash_password("Password123!")
    
    users = [
        {"name": "Registrar", "email": "registrar@jbu.edu.ng", "is_superuser": True},
        {"name": "Deputy Registrar", "email": "deputy@jbu.edu.ng", "is_superuser": False},
        {"name": "Confidential Secretary", "email": "secretary@jbu.edu.ng", "is_superuser": False},
        {"name": "Admissions Officer", "email": "admissions@jbu.edu.ng", "is_superuser": False},
        {"name": "Exams Officer", "email": "exams@jbu.edu.ng", "is_superuser": False},
        {"name": "HR Officer", "email": "hr@jbu.edu.ng", "is_superuser": False},
        {"name": "ICT Admin", "email": "ict@jbu.edu.ng", "is_superuser": True},
        {"name": "Test Student", "email": "student@jbu.edu.ng", "is_superuser": False},
    ]
    
    role_mapping = {
        "registrar@jbu.edu.ng": ["REG"],
        "deputy@jbu.edu.ng": ["DREG"],
        "secretary@jbu.edu.ng": ["SEC"],
        "admissions@jbu.edu.ng": ["ADM"],
        "exams@jbu.edu.ng": ["EXR"],
        "hr@jbu.edu.ng": ["HR"],
        "ict@jbu.edu.ng": ["ICT"],
        "student@jbu.edu.ng": ["STU"],
    }
    
    for user_data in users:
        existing = db.query(User).filter(User.email == user_data["email"]).first()
        if not existing:
            user = User(
                name=user_data["name"],
                email=user_data["email"],
                password_hash=password_hash,
                is_active=True,
                is_superuser=user_data["is_superuser"],
            )
            db.add(user)
    
    db.flush()
    
    # Assign roles
    for email, role_codes in role_mapping.items():
        user = db.query(User).filter(User.email == email).first()
        if user:
            for role_code in role_codes:
                role = db.query(Role).filter(Role.code == role_code).first()
                if role:
                    existing_role = db.query(UserRole).filter(
                        UserRole.user_id == user.id,
                        UserRole.role_id == role.id
                    ).first()
                    if not existing_role:
                        user_role = UserRole(user_id=user.id, role_id=role.id)
                        db.add(user_role)
    
    db.commit()
    print("✓ Users seeded")


def seed_students():
    """Seed sample students."""
    # Check if students already exist
    existing_count = db.query(Student).count()
    if existing_count > 0:
        print(f"✓ Students already seeded ({existing_count} students)")
        return
    
    # Sample Nigerian names
    names = [
        ("Adebayo", "Olumide", "Femi"),
        ("Chukwuma", "Ngozi", "Ada"),
        ("Ibrahim", "Amina", "Fatima"),
        ("Oluwaseun", "David", "Samuel"),
        ("Chioma", "Obioma", "Nkechi"),
        ("Musa", "Abubakar", "Ibrahim"),
        ("Folake", "Bimpe", "Adeola"),
        ("Emeka", "Chidi", "Nnamdi"),
        ("Amina", "Hauwa", "Zara"),
        ("Seyi", "Tunde", "Bola"),
    ]
    
    faculties = ["Science", "Arts", "Engineering", "Business", "Law"]
    departments = ["Computer Science", "Mathematics", "English", "Mechanical Engineering"]
    programmes = ["B.Sc Computer Science", "B.Sc Mathematics", "BA English", "B.Eng Mechanical"]
    
    for i, (surname, firstname, othername) in enumerate(names):
        student = Student(
            dli=f"DLI{i+1:04d}",
            jamb_reg=f"JAMB{i+1:05d}",
            surname=surname,
            firstname=firstname,
            othernames=othername,
            faculty=faculties[i % len(faculties)],
            department=departments[i % len(departments)],
            programme=programmes[i % len(programmes)],
            level=str((i % 4 + 1) * 100),
            email=f"student{i+1}@jbu.edu.ng",
            phone=f"081{i:07d}",
            admission_date=date(2020, 9, 1),
            dob=date(2000 + i, 1, 1),
            status="active",
        )
        db.add(student)
    
    db.commit()
    print("✓ Students seeded (10 students)")


def seed_staff():
    """Seed sample staff."""
    # Check if staff already exist
    existing_count = db.query(Staff).count()
    if existing_count > 0:
        print(f"✓ Staff already seeded ({existing_count} staff)")
        return
    
    staff_data = [
        ("Professor Adeyemi", "Mathematics", "Professor", "001"),
        ("Dr. Chioma Okeke", "Computer Science", "Senior Lecturer", "002"),
        ("Mrs. Folake Adebayo", "Administration", "Administrator", "003"),
        ("Mr. Ibrahim Musa", "Library", "Librarian", "004"),
        ("Dr. Nkechi Eze", "English", "Lecturer", "005"),
    ]
    
    for i, (name, dept, title, num) in enumerate(staff_data):
        parts = name.split()
        surname = parts[-1]
        firstname = parts[0]
        othernames = " ".join(parts[1:-1]) if len(parts) > 2 else None
        
        staff = Staff(
            staff_no=f"STF/{dept[:3].upper()}/{2020+i:03d}",
            surname=surname,
            firstname=firstname,
            othernames=othernames,
            email=f"staff{i+1}@jbu.edu.ng",
            role_title=title,
            department=dept,
            appointment_date=date(2019, 1, 1),
            status="active",
        )
        db.add(staff)
    
    db.commit()
    print("✓ Staff seeded (5 staff)")


def main():
    """Run all seed functions."""
    print("Seeding database...")
    
    try:
        seed_roles()
        seed_users()
        seed_students()
        seed_staff()
        
        print("\n✓ Database seeding completed successfully!")
        
    except Exception as e:
        print(f"\n✗ Error seeding database: {e}")
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()

