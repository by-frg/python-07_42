#!/usr/bin/env python3
import ex0

factory_flame: ex0.CreatureFactory = ex0.FlameFactory()
factory_aqua: ex0.CreatureFactory = ex0.AquaFactory()


def test_factory(factory: ex0.CreatureFactory) -> None:
    base: ex0.Creature = factory.create_base()
    evolved: ex0.Creature = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def test_battle(
                factory1: ex0.CreatureFactory,
                factory2: ex0.CreatureFactory
               ) -> None:
    creature1: ex0.Creature = factory1.create_base()
    creature2: ex0.Creature = factory2.create_base()
    print(creature1.describe())
    print(" vs.")
    print(creature2.describe())
    print(" fight!")
    print(creature1.attack())
    print(creature2.attack())


print("Testing factory")
test_factory(factory_flame)

print("\nTesting factory")
test_factory(factory_aqua)

print("\nTesting battle")
test_battle(factory_flame, factory_aqua)
