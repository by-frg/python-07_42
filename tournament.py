#!/usr/bin/env python3
import ex2
import ex1


strategy = ex2.NormalStrategy()
factory_fire = ex1.FlameFactory()

creature1 = factory_fire.create_base()
print(strategy.act(creature1))