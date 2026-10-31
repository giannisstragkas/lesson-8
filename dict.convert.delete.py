a_list = [('name', 'Natasha Roumania'), ('alias', 'Black widow')]
print(a_list)
hero = dict(a_list)
hero['ability'] = 'hand-to-hand combat'
print(hero)
hero.pop('name')
print(hero)
hero.clear()
print(hero)

