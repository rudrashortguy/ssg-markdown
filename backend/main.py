"""
Static site generator from markdown
"""

from fastapi import FastAPI
import import os
import zipfile
import io
import yaml
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="ssg-markdown", description="Static site generator from markdown")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "ssg-markdown"}


@app.get("/api/info")
async def info():
    return {"name": "ssg-markdown", "description": "Static site generator from markdown"}
