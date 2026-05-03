from src.database.config import supabase
import bcrypt

def check_teacher_exists(username):
    response = supabase.table("teachers").select("username").eq("username", username).execute()
    return len(response.data) > 0
  
def hash_password(password):
    return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

def create_teacher(username, password, name):
    hashed_password = hash_password(password)
    data = { "username": username, "password": hashed_password, "name": name }
    response = supabase.table("teachers").insert(data).execute()
    return response.data

def teachers_login(username, password):
    response = supabase.table("teachers").select("*").eq("username", username).execute()

    if not response.data:
        return None
    
    teacher = response.data[0]

    if bcrypt.checkpw(password.encode('utf-8'), teacher["password"].encode('utf-8')):
        teacher.pop("password", None) 
        return teacher
    
    return None 

def get_all_students():
    response = supabase.table("students").select("*").execute()
    return response.data