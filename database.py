

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0fd9c1f6a8dd46e8aeb1bac9295a1bea-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMyNDEyOTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkZDZhLWIwMDEtNzk4Ny04OWRiLTFkNTA4YzAxNTUyOCJdfSwicnciOnsibnMiOlsiMDE5Y2RkNmEtYjAwMS03OTg3LTg5ZGItMWQ1MDhjMDE1NTI4Il19fSwicmlkIjoiNmFiNDUwNjYtN2IwNC00NjkzLWFlYTUtYmE3ZjZiY2MyYWYxIn0.KffcaW6iql4OoL7UZPheNEgrnJVFn9b8M7OvXvF-sxqZRRe4KmTa-HQfGlch3JqMvBz7nUhfmIuRBFAHBPZgAA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

