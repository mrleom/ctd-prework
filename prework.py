# This program helps a soccer coach choose a training activity based on attendance.

coach_name = "Jason"
players_attending = 12

print(f"Coach {coach_name} has {players_attending} players attending today's soccer practice.")

if players_attending >= 12:
    print("There are enough players for a full-team tactical game.")
elif players_attending >= 6:
    print("The coach should organize a small-sided game.")
else:
    print("The coach should organize an individual skills session.")
