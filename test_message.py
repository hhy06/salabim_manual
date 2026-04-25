import pytest
from message import Message


class DummyAgent:
    pass


def test_message_creation():
    sender = DummyAgent()
    receiver = DummyAgent()
    msg_type = "test_type"
    payload = {"key": "value"}

    msg = Message(sender=sender, receiver=receiver, type=msg_type, payload=payload)

    assert msg.sender is sender
    assert msg.receiver is receiver
    assert msg.type == msg_type
    assert msg.payload == payload


def test_message_equality():
    sender = DummyAgent()
    receiver = DummyAgent()
    msg_type = "test_type"
    payload = {"key": "value"}

    msg1 = Message(sender=sender, receiver=receiver, type=msg_type, payload=payload)
    msg2 = Message(sender=sender, receiver=receiver, type=msg_type, payload=payload)

    assert msg1 == msg2