 
from db.db_connection import db


def get_admin_by_email(email):
    return db.admin.find_one({"email": email})



