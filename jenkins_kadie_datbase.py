nct_dict = {
    'Units' : {
        'Wayv' : {
            'Kun' : 'Leader', 
            'Ten' : 'Dancer', 
            'Winwin' : 'Actor', 
            'Hendery' : 'Rapper', 
            'Xiaojun' : 'Singer', 
            'Yangyang' : 'Maknae'
        },
        'NCT127' : {
            'Taeyong' : 'Leader',
            'Taeil' : 'Oldest',
            'Johnny' : 'Tallest',
            'Yuta' : 'Japanese Rockstar',
            'Doyoung' : 'Singer',
            'Jaehyun' : 'Westside',
            'Jungwoo' : 'The member with the best hair',
            'Mark' : 'Rapper',
            'Haechan' : 'Maknae'
    },
        'NCT Dream': {
            'Mark' : 'Leader',
            'Renjun' : 'Injun',
            'Jeno' : 'Captain',
            'Haechan' : 'Singer',
            'Jaemin' : 'Princess',
            'Chenle' : 'Basketball Star',
            'Jisung' : 'Maknae'
        },
        'NCT Wish' : {
            'Oh Sion' : 'Oldest',
            'Maeda Riku' : 'Cute',
            'Tokuno Yushi' : 'Yes',
            'Kim Daeyoung' : 'Possible Leader',
            'Ryo' : 'Bestie',
            'Fujinada Sakuya' : 'Maknae'
        },
        'NCT U': {
            'Kun' : 'Leader', 
            'Ten' : 'Dancer', 
            'Winwin' : 'Actor', 
            'Hendery' : 'Rapper', 
            'Xiaojun' : 'Singer', 
            'Yangyang' : 'Maknae',
            'Taeyong' : 'Leader',
            'Taeil' : 'Oldest',
            'Johnny' : 'Tallest',
            'Yuta' : 'Japanese Rockstar',
            'Doyoung' : 'Singer',
            'Jaehyun' : 'Westside',
            'Jungwoo' : 'The member with the best hair',
            'Mark' : 'Rapper' and 'Leader',
            'Haechan' : 'Maknae' and 'Sunflower',
            'Renjun' : 'Injun',
            'Jeno' : 'Captain',
            'Jaemin' : 'Princess',
            'Chenle' : 'Basketball Star',
            'Jisung' : 'Maknae',
            'Oh Sion' : 'Oldest',
            'Maeda Riku' : 'Cute',
            'Tokuno Yushi' : 'Yes',
            'Kim Daeyoung' : 'Possible Leader',
            'Ryo' : 'Bestie',
            'Fujinada Sakuya' : 'Maknae'
        }
    },
    'Members' : {
        'Moon Taeil' : 'NCT127',
        'Suh Youngho' : 'NCT127',
        'Lee Taeyong' : 'NCT127',
        'Nakomota Yuta' : 'NCT127',
        'Qian Kun' : 'Wayv',
        'Kim Dongyoung' : 'NCT127',
        'Chittaphon Leechaiyapornkul' : 'Wayv',
        'Jeong Yoonho' : 'NCT127',
        'Dong Sicheng' : 'Wayv',
        'Kim Jungwoo' : 'NCT127',
        'Lee Minhyung' : 'NCT127' and 'NCT Dream',
        'Xiao Dejun' : 'Wayv',
        'Huang Guanheng' : 'Wayv',
        'Hwang Renjun' : 'NCT Dream',
        'Lee Jeno' : 'NCT Dream',
        'Lee Donghyuck' : 'NCT127' and 'NCT Dream',
        'Na Jaemin' : 'NCT Dream',
        'Liu Yangyang' : 'Wayv',
        'Zhong Chenle' : 'NCT Dream',
        'Park Jisung' : 'NCT Dream',
        'Oh Sion' : 'NCT Wish',
        'Maeda Riku' : 'NCT Wish',
        'Tokuno Yushi' : 'NCT Wish',
        'Kim Daeyoung' : 'NCT Wish',
        'Ryo' : 'NCT Wish',
        'Fujinada Sakuya' : 'NCT Wish'
    }
}

class NCT:
    def __init__(self):
        self.units = nct_dict['Units']
        self.members = nct_dict['Members']

    def add(self, type, pick):
        if type == 1:
            self.units[pick] = {}
        elif type == 2:
            self.members[pick] = None

    def remove(self, type, pick):
        if type == 1:
            self.units.pop(pick, None)
        elif type == 2:
            self.members.pop(pick, None)

    def report(self, type):
        if type == 1:
            print('\nInventory')
            print('\nUnits:')
            for unit, members in self.units.items():
                print(f"{unit}:")
                for member, position in members.items():
                    print(f"  {member} : {position}")
            print('\nMembers:')
            for member, unit in self.members.items():
                print(f"  {member} : {unit}")
        elif type == 2:
            print('\nUnits Inventory:')
            for unit, members in self.units.items():
                print(f"{unit}:")
                for member, position in members.items():
                    print(f"  {member} : {position}")
        elif type == 3:
            print('\nMembers Inventory:')
            for member, unit in self.members.items():
                print(f"  {member} : {unit}")

    def update(self, type, identifier, field, new_value):
        if type == 1:
            if identifier in self.units:
                if field in self.units[identifier]:
                    self.units[identifier][field] = new_value
                    print(f"\nSuccessfully updated {field} for {identifier} to {new_value}")
                else:
                    print(f"\nMember {field} not found in unit {identifier}.")
            else:
                print(f"\nUnit {identifier} not found.")
        elif type == 2:
            if identifier in self.members:
                self.members[identifier] = new_value
                print(f"\nSuccessfully updated unit for {identifier} to {new_value}")
            else:
                print(f"\nMember {identifier} not found.")


nct = NCT()

stop = {'quit', 'q'}
add = {'add', 'a'}
remove = {'remove', 'r'}
update = {'update', 'u'}
inventory = {'print', 'p'}

while True:
    start_message = input('What do you want to do? ').lower()

    if start_message in stop:
        break

    if start_message in remove:
        print('\nPlease select an option: ')
        print('1: Units')
        print('2: Members\n')

        option = int(input(':> '))

        if option == 1:
            print('\nPlease enter the unit you wish to remove: ')
            pick = str(input(':> '))
            if pick in nct_dict['Units']:
                nct.remove(option, pick)
                print('\nSuccessfully removed!')
            elif pick not in nct_dict['Units']:
                print('That unit already does not exist')

        elif option == 2:
            print('\nPlease enter the member you wish to remove: ')
            pick = str(input(':> '))
            if pick in nct_dict['Members']:
                nct.remove(option, pick)
                print('\nSuccessfully removed!')
            elif pick not in nct_dict['Members']:
                print('That member already does not exist')

    elif start_message in add:
        print('\nPlease select an option: ')
        print('1: Units')
        print('2: Members\n')

        option = int(input(':> '))

        if option == 1:
            print('\nPlease enter the unit you wish to add: ')
            pick = str(input(':> '))
            if pick not in nct_dict['Units']:
                nct.add(option, pick)
                print('\nSuccessfully added!')
            elif pick in nct_dict['Units']:
                print('That unit already exists')

        elif option == 2:
            print('\nPlease enter the member you wish to add: ')
            pick = str(input(':> '))
            if pick not in nct_dict['Members']:
                nct.add(option, pick)
                print('\nSuccessfully added!')
            elif pick in nct_dict['Members']:
                print('That member already exists')

    elif start_message in inventory:
        print('\n What would you like to see?')
        print('1: All')
        print('2: Units')
        print('3: Members\n')
        option = int(input(':> '))

        if option == 1:
            nct.report(option)
        elif option == 2:
            nct.report(option)
        elif option == 3:
            nct.report(option)

    elif start_message in update:
        print('\nPlease select an option: ')
        print('1: Unit')
        print('2: Member\n')

        option = int(input(':> '))

        if option == 1:
            print('\nPlease enter the unit you wish to update: ')
            identifier = str(input(':> '))
            field = str(input('Enter the member to update: '))
            new_value = str(input('Enter the new position: '))
            nct.update(option, identifier, field, new_value)

        elif option == 2:
            print('\nPlease enter the member you wish to update: ')
            identifier = str(input(':> '))
            field = str(input('Enter the unit to update: '))
            new_value = str(input('Enter the new unit: '))
            nct.update(option, identifier, field, new_value)

    else:
        print('\nInvalid command. Please try again.')