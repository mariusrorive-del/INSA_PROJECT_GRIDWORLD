import pytest

from gridworld.s4.enemies import BaseEnemy, ChaserEnemy, HorizontalEnemy, VerticalEnemy
from testing.s4_fakes import FakeWorld, FixedRandom
from testing.s4_reference import legacy_trace


def play(actor, world, turns):
    """Update the actor several times and record its public state after each turn."""
    states = []
    for _ in range(turns):
        actor.update(world, FixedRandom())
        states.append(actor.to_state())
    return states


def test_horizontal_preserves_the_supplied_behavior():
    expected = legacy_trace("horizontal", "h-1", 3, 2, FakeWorld(width=5), 5)
    actor = HorizontalEnemy("h-1", 3, 2)
    world, rng = FakeWorld(width=5), FixedRandom()
    actual = []
    for _ in range(5):
        actor.update(world, rng)
        actual.append(actor.to_state())
    assert actual == expected
    assert [state["x"] for state in actual] == [3, 2, 1, 1, 2]


def test_vertical_preserves_the_supplied_behavior():
    expected = legacy_trace("vertical", "v-1", 2, 3, FakeWorld(height=5), 5)
    actual = play(VerticalEnemy("v-1", 2, 3), FakeWorld(height=5), 5)
    assert actual == expected
    # Blocked at the bottom first: it reverses without moving, then goes north.
    assert [state["y"] for state in actual] == [3, 2, 1, 1, 2]
    assert all(state["x"] == 2 for state in actual)


def test_chaser_preserves_the_supplied_behavior():
    expected = legacy_trace("chaser", "c-1", 5, 5, FakeWorld(player=(1, 1)), 5)
    actual = play(ChaserEnemy("c-1", 5, 5), FakeWorld(player=(1, 1)), 5)
    assert actual == expected
    assert [(state["x"], state["y"]) for state in actual] == [
        (5, 4), (5, 3), (5, 2), (5, 1), (4, 1),
    ]


def test_chaser_takes_the_first_allowed_step_in_order():
    # North would get closer but is blocked; east and south move away: it goes west.
    world = FakeWorld(player=(1, 1), blocked={(3, 2)})
    actor = ChaserEnemy("c-1", 3, 3)
    actor.update(world, FixedRandom())
    assert actor.get_position() == (2, 3)


def test_chaser_waits_when_no_step_gets_closer():
    world = FakeWorld(player=(1, 1), blocked={(2, 1), (1, 2)})
    actor = ChaserEnemy("c-1", 2, 2)
    actor.update(world, FixedRandom())
    assert actor.get_position() == (2, 2)


def test_enemies_ask_the_world_with_their_own_id():
    world = FakeWorld(player=(1, 1))
    for actor in (HorizontalEnemy("h-1", 3, 3), VerticalEnemy("v-1", 3, 3), ChaserEnemy("c-1", 5, 5)):
        world.queries.clear()
        actor.update(world, FixedRandom())
        assert world.queries
        assert {actor_id for actor_id, _, _ in world.queries} == {actor.id}


@pytest.mark.parametrize("enemy_class, appearance", [
    (HorizontalEnemy, "enemy.horizontal"),
    (VerticalEnemy, "enemy.vertical"),
    (ChaserEnemy, "enemy.chaser"),
])
def test_common_constructor_and_public_state(enemy_class, appearance):
    actor = enemy_class("e-1", 2, 3)          # the same (id, x, y) signature for every enemy
    assert isinstance(actor, BaseEnemy)
    assert actor.id == "e-1"
    assert actor.kind == "enemy"
    assert actor.get_position() == (2, 3)
    assert actor.to_state() == {
        "id": "e-1", "kind": "enemy", "x": 2, "y": 3, "appearance": appearance,
    }


def test_base_enemy_is_abstract():
    with pytest.raises(TypeError):
        BaseEnemy("e-1", 1, 1)


def test_modifying_the_exported_state_does_not_move_the_enemy():
    actor = HorizontalEnemy("h-1", 2, 2)
    state = actor.to_state()
    state["x"] = 99
    assert actor.get_position() == (2, 2)
    assert actor.to_state()["x"] == 2


def test_enemies_are_independent():
    world = FakeWorld(width=5)
    first, second = HorizontalEnemy("h-1", 2, 2), HorizontalEnemy("h-2", 2, 3)
    first.update(world, FixedRandom())
    assert first.get_position() == (3, 2)
    assert second.get_position() == (2, 3)
