from random import randrange
simpsons_family = {
    "Father": {
        'name': 'Homer Simpson',
        "occupation": "Επιθεωρητής ασφαλείας σε πυρηνικό εργοστάσιο",
        "catchphrases": ["D'oh!", "Woohoo!", "Mmm... donuts..."]
    },
    "Mother": {
        'name': 'Marge Simpson',
        "occupation": "Νοικοκυρά",
        "catchphrases": ["Hmmmm...", "Oh, Homie...", "Watch your language, Bart!"]
    },
   'children':[
       {
           "name": "Bart Simpson",
        "occupation": "Μαθητής / Ταραχοποιός",
        "catchphrases": ["Eat my shorts!", "Ay caramba!", "I didn't do it!"]
    },
    {
        "name": "Lisa Simpson",
        "occupation": "Μαθήτρια / Ακτιβίστρια",
        "catchphrases": ["If anyone wants me, I'll be in my room.", "Pablo Neruda said...", "Our school system is corrupt!"]
    },
    {
        "name": "Maggie Simpson",
        "occupation": "Μωρό",
        "catchphrases": ["*Ήχος πιπίλας*", "*Suck suck*", "Daddy?",]
}
   ],
}
print(simpsons_family['Father']['name'] + ': ' + simpsons_family["Father"]['catchphrases'][randrange(0, 3)])
print(simpsons_family["Mother"]['name'] + ': ' + simpsons_family["Mother"]['catchphrases'][randrange(0, 3)])
for i in range(3):
    print(simpsons_family['children'][i]['name'] + ': ' + simpsons_family["children"][i]['catchphrases'][randrange(0, 3)])
