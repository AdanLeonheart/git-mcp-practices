"""
SQLAlchemy models for Mergington High School API
"""

from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
from datetime import datetime

# Association table for many-to-many relationship between students and activities
student_activity_association = Table(
    'student_activity',
    Base.metadata,
    Column('student_email', String, ForeignKey('students.email'), primary_key=True),
    Column('activity_name', String, ForeignKey('activities.name'), primary_key=True),
    Column('signup_date', DateTime, default=datetime.utcnow)
)


class Activity(Base):
    """Model for extracurricular activities"""
    __tablename__ = "activities"

    name = Column(String, primary_key=True, index=True)
    description = Column(String)
    schedule = Column(String)
    max_participants = Column(Integer)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationship to students
    students = relationship(
        "Student",
        secondary=student_activity_association,
        back_populates="activities"
    )

    def to_dict(self):
        """Convert to dictionary format"""
        return {
            "name": self.name,
            "description": self.description,
            "schedule": self.schedule,
            "max_participants": self.max_participants,
            "participants": [s.email for s in self.students],
            "available_spots": self.max_participants - len(self.students)
        }


class Student(Base):
    """Model for students"""
    __tablename__ = "students"

    email = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # Relationship to activities
    activities = relationship(
        "Activity",
        secondary=student_activity_association,
        back_populates="students"
    )

    def to_dict(self):
        """Convert to dictionary format"""
        return {
            "email": self.email,
            "name": self.name,
            "activities": [a.name for a in self.activities],
            "num_signups": len(self.activities)
        }
