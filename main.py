import pygame
from pygame.locals import *
from sys import exit
from random import randint

pygame.init() #inicializa todas as função da biblioteca pygame

pygame.mixer.music.set_volume(0.20)
musica_fundo = pygame.mixer.music.load('sons/smw_course_clear.wav')
pygame.mixer.music.play(-1)

som_colisao = pygame.mixer.Sound('sons/smw_coin.wav')

"""Criando a tela"""
largura = 640
altura = 480

tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption('Snake game')

x_cobra = int(largura / 2) 
y_cobra = int(altura / 2)

velociade = 10
x_controle = velociade
y_controle = 0

x_maca = randint(40, 600)
y_maca = randint(50, 430)

fonte = pygame.font.SysFont('arial', 20, True, False)

relogio = pygame.time.Clock()
pontos = 0

corpo_cobra = []
comprimento_inicial = 5
morreu = False

def aumenta_cobra(corpo_cobra):
    for XeY in corpo_cobra:
        #XeY = [x, y]
        pygame.draw.rect(tela, (0,255,0), (XeY[0], XeY[1], 20, 20))

def reiniciar_jogo():
    global pontos, comprimento_inicial, x_cobra, y_cobra, posicao_cabeca, corpo_cobra, x_maca, y_maca, morreu
    pontos = 0
    comprimento_inicial = 5
    x_cobra = int(largura / 2) 
    y_cobra = int(altura / 2)
    posicao_cabeca = []
    corpo_cobra = []
    x_maca = randint(40, 600)
    y_maca = randint(50, 430)
    morreu = False

"""Loop principal - loop infinito"""
while True:
    relogio.tick(30)
    tela.fill((255,255,255))
    mensagem = f'Pontos: {pontos}'
    texto_formatado = fonte.render(mensagem, True, (0,0,0))
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()
        if event.type == KEYDOWN:
            if event.key == K_a:
                if x_controle == velociade:
                    pass
                else:
                    x_controle = -velociade
                    y_controle = 0
            if event.key == K_d:
                if x_controle == -velociade:
                    pass
                else:
                    x_controle = velociade
                    y_controle = 0
            if event.key == K_w:
                if y_controle == velociade:
                    pass
                else:
                    y_controle = -velociade
                    x_controle = 0
            if event.key == K_s:
                if y_controle == -velociade:
                    pass
                else:
                    y_controle = velociade
                    x_controle = 0
    

    x_cobra += x_controle
    y_cobra += y_controle

    cobra = pygame.draw.rect(tela, color=(0,255,0), rect=(x_cobra,y_cobra,20,20))
    maca = pygame.draw.rect(tela, color=(255,0,0), rect=(x_maca,y_maca,20,20))

    if cobra.colliderect(maca):
        x_maca = randint(40, 600)
        y_maca = randint(50, 430)
        pontos += 1
        som_colisao.play()
        comprimento_inicial += 1
    
    posicao_cabeca = []
    posicao_cabeca.append(x_cobra)
    posicao_cabeca.append(y_cobra)

    corpo_cobra.append(posicao_cabeca)

    if corpo_cobra.count(posicao_cabeca) > 1:
        fonte_2 = pygame.font.SysFont('arial', 20, True, True)
        mensagem = 'Game over! Pressione a tecla R para jogar novamente.'
        texto_formatado2 = fonte_2.render(mensagem, True, (0,0,0))
        ret_texto = texto_formatado2.get_rect()

        morreu = True
        while morreu:
            tela.fill((255,255,255))
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    exit()
                if event.type == KEYDOWN:
                    if event.key == K_r:
                        reiniciar_jogo()
            
            ret_texto.center = (largura//2, altura//2)
            tela.blit(texto_formatado2, ret_texto)
            pygame.display.update()

    if x_cobra > largura:
        x_cobra = 0
    elif x_cobra < 0:
        x_cobra = largura
    elif y_cobra < 0:
        y_cobra = altura
    elif y_cobra > altura:
        y_cobra = 0

    if len(corpo_cobra) > comprimento_inicial:
        del corpo_cobra[0]

    aumenta_cobra(corpo_cobra)


    tela.blit(texto_formatado, (450,40))
    pygame.display.update() #o jogo deve ser um processo continuo e sempre em atualização
