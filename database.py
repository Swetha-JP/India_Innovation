import sqlite3
import json
from datetime import datetime
import os

DB_PATH = "data/memory.db"

def init_database():
    """Initialize SQLite database with required tables"""
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Reports table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            summary TEXT,
            upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            uploaded_by TEXT
        )
    """)
    
    # Conversations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            language TEXT DEFAULT 'en',
            username TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Speeches table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS speeches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            content TEXT NOT NULL,
            language TEXT DEFAULT 'en',
            created_by TEXT,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Projects table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            type TEXT NOT NULL,
            budget REAL,
            impact_analysis TEXT,
            created_by TEXT,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # User activity log table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            action TEXT NOT NULL,
            details TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Notifications table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            message TEXT NOT NULL,
            is_read INTEGER DEFAULT 0,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    conn.commit()
    conn.close()

def save_report(title, content, summary, username=None):
    """Save report to database"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO reports (title, content, summary, uploaded_by) VALUES (?, ?, ?, ?)", 
                   (title, content, summary, username))
    conn.commit()
    report_id = cursor.lastrowid
    conn.close()
    return report_id

def get_all_reports():
    """Retrieve all reports"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, summary, upload_date FROM reports ORDER BY upload_date DESC")
    reports = cursor.fetchall()
    conn.close()
    return reports

def get_report_by_id(report_id):
    """Get specific report by ID"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM reports WHERE id = ?", (report_id,))
    report = cursor.fetchone()
    conn.close()
    return report

def save_conversation(question, answer, language="en", username=None):
    """Save Q&A conversation"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO conversations (question, answer, language, username) VALUES (?, ?, ?, ?)",
                   (question, answer, language, username))
    conn.commit()
    conn.close()

def get_recent_conversations(limit=10):
    """Get recent conversations"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT question, answer, language, timestamp FROM conversations ORDER BY timestamp DESC LIMIT ?", (limit,))
    conversations = cursor.fetchall()
    conn.close()
    return conversations

def save_speech(topic, content, language="en", username=None):
    """Save generated speech"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO speeches (topic, content, language, created_by) VALUES (?, ?, ?, ?)",
                   (topic, content, language, username))
    conn.commit()
    speech_id = cursor.lastrowid
    conn.close()
    return speech_id

def get_all_speeches():
    """Retrieve all speeches"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, topic, language, created_date FROM speeches ORDER BY created_date DESC")
    speeches = cursor.fetchall()
    conn.close()
    return speeches

def save_project(name, project_type, budget, impact_analysis, username=None):
    """Save project simulation"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO projects (name, type, budget, impact_analysis, created_by) VALUES (?, ?, ?, ?, ?)",
                   (name, project_type, budget, json.dumps(impact_analysis), username))
    conn.commit()
    project_id = cursor.lastrowid
    conn.close()
    return project_id

def get_all_projects():
    """Retrieve all projects"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, type, budget, created_date FROM projects ORDER BY created_date DESC")
    projects = cursor.fetchall()
    conn.close()
    return projects

def log_user_activity(username, action, details=""):
    """Log user activity"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO user_activity (username, action, details) VALUES (?, ?, ?)",
                   (username, action, details))
    conn.commit()
    conn.close()

def get_user_activity(username=None, limit=50):
    """Get user activity log"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    if username:
        cursor.execute("SELECT username, action, details, timestamp FROM user_activity WHERE username = ? ORDER BY timestamp DESC LIMIT ?", (username, limit))
    else:
        cursor.execute("SELECT username, action, details, timestamp FROM user_activity ORDER BY timestamp DESC LIMIT ?", (limit,))
    activity = cursor.fetchall()
    conn.close()
    return activity

def create_notification(username, message):
    """Create a notification for user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notifications (username, message) VALUES (?, ?)",
                   (username, message))
    conn.commit()
    conn.close()

def get_notifications(username, unread_only=False):
    """Get notifications for user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    if unread_only:
        cursor.execute("SELECT id, message, created_date FROM notifications WHERE username = ? AND is_read = 0 ORDER BY created_date DESC", (username,))
    else:
        cursor.execute("SELECT id, message, is_read, created_date FROM notifications WHERE username = ? ORDER BY created_date DESC", (username,))
    notifications = cursor.fetchall()
    conn.close()
    return notifications

def mark_notification_read(notification_id):
    """Mark notification as read"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE notifications SET is_read = 1 WHERE id = ?", (notification_id,))
    conn.commit()
    conn.close()

def get_dashboard_stats(username=None):
    """Get dashboard statistics"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    stats = {}
    
    if username:
        cursor.execute("SELECT COUNT(*) FROM reports WHERE uploaded_by = ?", (username,))
        stats['reports'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM speeches WHERE created_by = ?", (username,))
        stats['speeches'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM projects WHERE created_by = ?", (username,))
        stats['projects'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM conversations WHERE username = ?", (username,))
        stats['conversations'] = cursor.fetchone()[0]
    else:
        cursor.execute("SELECT COUNT(*) FROM reports")
        stats['reports'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM speeches")
        stats['speeches'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM projects")
        stats['projects'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM conversations")
        stats['conversations'] = cursor.fetchone()[0]
    
    conn.close()
    return stats
