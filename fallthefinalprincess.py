import random
import time
print("bem vindo ao fall the final princess")
nome = input("de um nome ao seu personagem ")
monstros = { 
    "globin":{"nome":"globin", "vida":100, "ataque":10,"nivel":1,},
    "slime":{"nome":"slime","vida":120,"ataque":20,"nivel":1,},
}
boses = {
    "kratos":{"nome":"kratos","vida":100,"ataque":30,"nivel":10,},
    "deus do trovao":{"nome ":"deus do trovao","vida":500,"nivel":50,"ataque":40,},
    "princesa" :{"nome":"princesa","vida":500,"ataque":50,"nivel":100,},
}
player = {"vida":120,
}
nivel = 1
moedas = 10
def menu():
    print(f"ola {nome}")
    print(f"nivel atual e {nivel}")
    print("1 ir pra vila")
    print("2 matar monstros")
    print("3 derrotar boses")
    print("4 ver inventario")
    print("5 sair")
espadas = {
    "espada de madeira":{"nome":"espada de madeira","ataque":50,},
    "espada de ouro":{"nome":"espada de ouro","ataque":40,},
    "espada de diamante":{"nome":"espada de diamante", " ataque":90,},
    "espada de ferro":{"nome":"espada de ferro","ataque":60,},
}
inventario = [espadas["espada de madeira"]["nome"], moedas, "moedas"]
bau_aleatorio = [espadas["espada de ouro"], espadas["espada de diamante"], "10 moedas", espadas["espada de ferro"]]
bau = ["10 moedas","pao"]
trocas = { 
    "espada de ferro":{"nome":"espada de ferro","valor":50,},
    "cenoura":{"nome":"cenoura","valor":10,},
    "espada de ouro":{"nome":"espada de ouro","valor":100,},
}
def escolha_vila():
    global moedas
    while True:
        print("1 fazer trocas")
        print("2 ver baus")
        print("3 sair")
        print("voce ganhou um bau")
        intem = random.choice(bau_aleatorio)
        print(f"voce ganhou{intem}")
        if intem == "10 moedas":
            moedas += 10
            print(f"moedas atuais sao {moedas}")
        print("abrindo....")
        time.sleep(4)
        print(f"voce ganhou {intem}")
        inventario.append(intem)
        try:
            rsp = int(input("escolha"))
        except ValueError:
            continue
            print("apenas numeros")
        if rsp == 1:
            print("trocas atuais", trocas)
            comprar = input("escolha um para comprar")
            if comprar in trocas:
                if trocas[comprar]["valor"] >= moedas:
                    print("voce n tem dinheiro suficente")
                else:
                    inventario.append(comprar)
                    print(f"item adicionado ao iventario")
        elif rsp ==2:
            print(f"itens {bau}")
            pegar = input("escolha um para pegar ")
            if pegar in bau:
                print("item nao esta no bau")
            else:
                inventario.append(pegar)
                print(f"intem {pegar} adicionado ao iventario")
        elif rsp == 3:
            saida = input("voce tem certeza? sim\ nao ")
            if saida == "sim":
                break
            elif saida == "nao":
                print("voltando")
def derrotar_bos():
    global nivel
    print("os boses atuais sao", list(boses))

    while True:
        escolha = input("escolha um boss")
        if escolha in boses:
            break
        print("invalido")

    espada = input("escolha uma espada")
    if espada not in espadas or espadas[espada] not in inventario:
        print("voce n tem essa espada")
        return

    if nivel < boses[escolha]["nivel"]:
        print("voce n tem nivel suficiente")
        return

    vida_bos = boses[escolha]["vida"]
    vida_player = player["vida"]

    while True:
        input("aperte enter para atacar")
        dano = espadas[espada]["ataque"]
        vida_bos -= dano
        print(f"voce deu {dano}")

        if vida_bos <= 0:
            nivel += 20
            print("voce subiu de nivel")
            break

        dano_bos = boses[escolha]["ataque"]
        vida_player -= dano_bos
        print(f"o bos deu {dano_bos}")

        if vida_player <= 0:
            print("voce morreu")
            break
def derrotar_monstros():
    global nivel
    esc = input("globin ou slime")
    if esc in monstros:
        print("ok")
    else:
        print("nao tem essa opcao")
        return
    espadao = input("escolha uma espada")
    if espadao not in inventario or espadao not in espadas:
        print("voce n tem esssa espada")
        return
    vida_monstro = monstros[esc]["vida"]
    vida_player = player["vida"]
    while vida_player > 0 and monstros [esc]["vida"] > 0:

            input("aperte enter para atacar")
            matar = espadas[espadao]["ataque"]
            print(matar)
            vida_monstro -= matar
            if vida_monstro <=0:
                nivel+=1
                print("voce matou")
                break
            else:
                if player["vida"] <=0:
                    print("voce morreu")
                    break
while True:
    menu()
    try:
        uu = int(input("escolha "))
    except ValueError:
        print("apenas numeros")
        continue

    if uu == 1:
        escolha_vila()
    elif uu == 2:
        derrotar_monstros()
    elif uu == 3:
        derrotar_bos()
    elif uu == 4:
        print(f"inventario atual e", list(inventario))
    elif uu == 5:
        sai = input("voce tem certeza sim / nao ")
        if sai == "sim":
            print("saindo")
            break
