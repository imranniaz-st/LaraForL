import subprocess

def create_database(name, user="root", password=""):
    cmd = f"mysql -u {user} -p{password} -e 'CREATE DATABASE IF NOT EXISTS {name};'"
    subprocess.call(cmd, shell=True)
