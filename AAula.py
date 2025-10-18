#tupla = 'miguel','camila'
#print (tupla[0]) 

lpessoas ={'miguel@gmail.com': 'Miguel',
'alex@gmail.com':'Alex',
'vitoria@gmail.com':'Vitoria'}

email= input('Digite um Email: ')
nome= input('Digite um nome: ')

if email in lpessoas: 
    print('Nome esta no conjunto')
    removeBool=input('Deseja remove-lo?')
    if(removeBool=='sim'):
        del lpessoas[email]
        #lpessoas.remove(email)
else:
    print('Nome não esta no conjunto')
    addBool = input('Deseja adiciona-lo?')
    if(addBool == 'sim'):
        lpessoas[email] = nome
        #lpessoas.add(email)

print(lpessoas)
    
