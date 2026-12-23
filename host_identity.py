
import platform, os

os.system('clear')

hostname = platform.node() # Computer Hostname.
release = platform.release() # OS release identifier(often kernel release on linux).
version = platform.version() # More detailed OS version/build information.
machine = platform.machine() # Machine architecture.
system_name = platform.system() # Operating system name.
python_version = platform.python_version() # Installed python version.
cwd = os.getcwd() # current working directory.
login_user = os.getlogin() # Display the current user.
homedir = os.path.expanduser("~") # Display Home Directory .





print(f"Hostname: {hostname}")
print(f"Release (version): {release}")
print(f"Version: {version}")
print(f"Machine Architecture: {machine}")
print(f"Operating System: {system_name}")
print(f"Python Version: {python_version}")
print(f"Current Working Directory {cwd}")
print(f"Current user: {login_user}")
print(f"Home Dir: {homedir}")


