import subprocess

def start_server(project_path, php_bin="php", port=8000):
    try:
        cmd = f"{php_bin} artisan serve --host=127.0.0.1 --port={port}"
        subprocess.Popen(cmd, shell=True, cwd=project_path)
        return True
    except:
        return False

def stop_server():
    subprocess.Popen("pkill -f 'artisan serve'", shell=True)
