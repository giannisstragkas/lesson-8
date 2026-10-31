heroes_weapons = {
   'black panther': 'anti-metal claws',
    'wolverine': 'Claws',
    'ultron': 'plasma weapons',
    'spiderman': 'web-shooters',
    'beast': 'Claws',
    'venom': 'web-shooters'
}
print('Key-value loop:')
for key, value in heroes_weapons.items():
    print(key + ' has ' + value)
print('\nOrdered key loop:')
for key in sorted(heroes_weapons.keys()):
    print(key + ' has ' + heroes_weapons[key])
print('\nWeapons gallery:')
for value in set(heroes_weapons.values()):
    print(value)

