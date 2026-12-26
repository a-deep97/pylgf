from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from pylgf import Engine, Entity, Sound

HIT = Sound("hit.wav")
JUMP = Sound("jump.wav")


def make_engine(entities, audio=None):
    engine = Engine(audio=audio)
    engine.game = SimpleNamespace(entities=entities, update=lambda dt: None)
    return engine


def test_only_the_calling_entity_makes_its_sound():
    first, second = Entity(), Entity()
    first.sounds["hit"] = HIT
    second.sounds["hit"] = JUMP
    audio = Mock()

    first.play_sound("hit")
    make_engine([first, second], audio)._update(0.016)

    audio.play.assert_called_once_with(HIT)


def test_sound_is_played_once():
    entity = Entity()
    entity.sounds["hit"] = HIT
    audio = Mock()
    engine = make_engine([entity], audio)

    entity.play_sound("hit")
    engine._update(0.016)
    engine._update(0.016)

    assert audio.play.call_count == 1


def test_unknown_event_raises():
    with pytest.raises(KeyError):
        Entity().play_sound("hit")


def test_queue_is_cleared_without_audio():
    entity = Entity()
    entity.sounds["hit"] = HIT
    entity.play_sound("hit")

    make_engine([entity])._update(0.016)

    assert entity.take_pending_sounds() == []
