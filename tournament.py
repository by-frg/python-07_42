#!/usr/bin/env python3
import ex2
import ex1
import ex0

# Factories
fire_fac = ex0.FlameFactory()
heal_fac = ex1.HealingCreatureFactory()
aqua_fac = ex0.AquaFactory()
transf_fac = ex1.TransformCreatureFactory()

# Strategies
norm_stg = ex2.NormalStrategy()
def_stg = ex2.DefensiveStrategy()
agg_stg = ex2.AggressiveStrategy()

# CREATURES
# flameling = fire_fac.create_base()
# sproutling = heal_fac.create_base()
# aquabub = aqua_fac.create_base()
# shiftling = transf_fac.create_base()


def battle(
            opponents: list[tuple[ex0.CreatureFactory, ex2.BattleStrategy]]
          ) -> None:
    opon = [op[0].create_base() for op in opponents]
    stra = [op[1] for op in opponents]
    if len(opon) < 2:
        print("Opponents need to be more than 1!")
    elif len(opon) == 2:
        print("* Battle *")
        print(opon[0].describe())
        print(" vs.")
        print(opon[1].describe())
        print(" now fight!")
        try:
            stra[0].act(opon[0])
            stra[1].act(opon[1])
        except Exception as e:
            print(f"Battle error, aborting tournament: {e}")
    else:
        for i in range(len(opon)):
            if i == len(opon) - 1:
                break
            else:
                for j in range(i + 1, len(opon)):
                    print("\n* Battle *")
                    print(opon[i].describe())
                    print(" vs.")
                    print(opon[j].describe())
                    print(" now fight!")
                    try:
                        stra[i].act(opon[i])
                        stra[j].act(opon[j])
                    except Exception as e:
                        print(f"Battle error, aborting tournament: {e}")


# TOURNAMENTS
print("Tournament 0 (basic)")
print(" [ (Flameling+Normal), (Healing+Defensive) ]")
print("*** Tournament ***")
print("2 opponents involved\n")
battle([(fire_fac, norm_stg), (heal_fac, def_stg)])

print("\n*** Tournament 1 (error) ***")
print(" [ (Flameling+Aggressive), (Healing+Defensive) ]")
print("*** Tournament ***")
print("2 opponents involved\n")
battle([(fire_fac, agg_stg), (heal_fac, def_stg)])

print("\n*** Tournament 2 (multiple) ***")
print(" [ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
print("*** Tournament ***")
print("3 opponents involved\n")
battle([(aqua_fac, norm_stg), (heal_fac, def_stg), (transf_fac, agg_stg)])
