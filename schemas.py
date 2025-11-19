"""
Database Schemas

Define your MongoDB collection schemas here using Pydantic models.
Each Pydantic model represents a collection in your database.
Class name is lowercased to get the collection name, e.g. StudentProfile -> "studentprofile".
"""

from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, List
from datetime import datetime

# --- App Schemas ---

class StudentProfile(BaseModel):
    name: str = Field(..., description="Student name")
    grade: Optional[str] = Field(None, description="Class/Grade (e.g., 10, +2, BSc)")
    region: Optional[str] = Field("Nepal", description="Region or city (e.g., Kathmandu)")
    interests: Optional[List[str]] = Field(default_factory=list, description="Areas of interest")
    theme: str = Field("mountains", description="Parallax theme: mountains | jungle | snow")
    preferred_layers: Optional[List[str]] = Field(default_factory=list, description="Selected visual layers")
    avatar_url: Optional[HttpUrl] = Field(None, description="Profile avatar URL")

class Resource(BaseModel):
    title: str
    url: HttpUrl
    category: str = Field(..., description="scholarships | exams | tutorials | news")
    region: Optional[str] = Field("Nepal", description="Region relevance")
    tags: Optional[List[str]] = Field(default_factory=list)

class Task(BaseModel):
    profile_name: str = Field(..., description="Associated student name")
    title: str
    due_date: Optional[datetime] = None
    completed: bool = False

# Example schemas kept for reference (unused directly by the app)
class User(BaseModel):
    name: str
    email: str
    address: str
    age: Optional[int] = None
    is_active: bool = True

class Product(BaseModel):
    title: str
    description: Optional[str] = None
    price: float
    category: str
    in_stock: bool = True
