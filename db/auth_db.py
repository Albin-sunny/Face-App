from db.db_utils import get_user_by_email
from db.admin_db import get_admin_by_email

def get_account_by_email(email):
    user = get_user_by_email(email)
    if user:
        return user

    admin = get_admin_by_email(email)
    if admin:
        return admin

    return None
