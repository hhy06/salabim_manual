from dataclasses import dataclass

@dataclass
class Message:
    sender: object # expect: sender/receiver are salabim agents.
    receiver: object 
    title: object # expect: string.
    token: object # expect this to be uuid, unique in a  message/reply pair. 
    payload: object # dict of undermined structure

