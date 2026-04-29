# db/base.py
from app.models.User import User
from app.models.Conversations import Conversations
from app.models.Messages import Messages
from app.models.Presences import Presences


all_models = [User, Conversations, Messages, Presences]