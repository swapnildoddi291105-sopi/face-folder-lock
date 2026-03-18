import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__),'..')))

from src.auth_engine import AuthEngine

engine = AuthEngine()
print(f"Look at camera....")
success, name = engine.authenticate()

if success:
    print(f"Access granted!! welcome {name}!")
else:
    print("Access dined face not recognize")