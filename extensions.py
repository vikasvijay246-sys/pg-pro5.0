"""
extensions.py — Shared Flask extension instances
Import these everywhere to avoid circular imports
"""
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_socketio import SocketIO
from flask_bcrypt import Bcrypt
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

db       = SQLAlchemy()
jwt      = JWTManager()
socketio = SocketIO()
bcrypt   = Bcrypt()
cors     = CORS()
limiter  = Limiter(key_func=get_remote_address, default_limits=[])
