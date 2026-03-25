import pygame
import random
import sys

pygame.init()
pygame.mixer.init()

info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)

pygame.display.set_caption("Game Matematika Anak")

WHITE = (255,255,255)
BLACK = (0,0,0)
BLUE = (80,170,230)
GREEN = (0,220,120)
RED = (255,100,100)
YELLOW = (255,220,0)
PURPLE = (170,120,255)

font_title = pygame.font.SysFont(None, int(HEIGHT*0.045))
font_big = pygame.font.SysFont(None, int(HEIGHT*0.060))
font_mid = pygame.font.SysFont(None, int(HEIGHT*0.040))
font_small = pygame.font.SysFont(None, int(HEIGHT*0.030))
font_credit = pygame.font.SysFont(None, int(HEIGHT*0.025))

clock = pygame.time.Clock()

# SOUND
def sound_correct():
    pygame.mixer.Sound.play(pygame.mixer.Sound(buffer=b'\x00\x7f'*500))

def sound_wrong():
    pygame.mixer.Sound.play(pygame.mixer.Sound(buffer=b'\x7f\x00'*800))

# STAR
stars=[]
def create_star():
    for i in range(8):
        stars.append([
            random.randint(0, WIDTH),
            random.randint(int(HEIGHT*0.2), int(HEIGHT*0.4)),
            random.randint(4,8)
        ])

def draw_stars():
    for star in stars:
        pygame.draw.circle(screen, YELLOW, (star[0], star[1]), star[2])
        star[1]-=3

# FEEDBACK
feedback_text=""
feedback_color=BLACK
feedback_time=0

def show_feedback(text,color):
    global feedback_text,feedback_color,feedback_time
    feedback_text=text
    feedback_color=color
    feedback_time=pygame.time.get_ticks()

def draw_feedback():
    if pygame.time.get_ticks()-feedback_time<1200:
        txt=font_big.render(feedback_text,True,feedback_color)
        screen.blit(txt,(WIDTH/2-txt.get_width()/2, HEIGHT*0.15))

# HEWAN
def draw_animals():
    pygame.draw.circle(screen,(255,200,150),(int(WIDTH*0.15),int(HEIGHT*0.25)),40)
    pygame.draw.circle(screen,(255,200,150),(int(WIDTH*0.12),int(HEIGHT*0.22)),15)
    pygame.draw.circle(screen,(255,200,150),(int(WIDTH*0.18),int(HEIGHT*0.22)),15)

    pygame.draw.circle(screen,(220,220,255),(int(WIDTH*0.85),int(HEIGHT*0.25)),35)
    pygame.draw.rect(screen,(220,220,255),(int(WIDTH*0.83),int(HEIGHT*0.17),10,30))
    pygame.draw.rect(screen,(220,220,255),(int(WIDTH*0.86),int(HEIGHT*0.17),10,30))

    pygame.draw.circle(screen,(180,140,100),(int(WIDTH*0.5),int(HEIGHT*0.12)),30)

# =============================
# 5 LEVEL SOAL
# =============================
def generate_question(level,kid):

    if kid:
        a=random.randint(1,5)
        b=random.randint(1,5)
        return f"{a} + {b}",a+b

    # LEVEL 1
    if level==1:
        a=random.randint(1,10)
        b=random.randint(1,10)
        return f"{a} + {b}",a+b

    # LEVEL 2
    if level==2:
        a=random.randint(5,20)
        b=random.randint(1,10)
        return f"{a} - {b}",a-b

    # LEVEL 3
    if level==3:
        a=random.randint(2,10)
        b=random.randint(2,5)
        return f"{a} x {b}",a*b

    # LEVEL 4
    if level==4:
        b=random.randint(2,10)
        ans=random.randint(2,10)
        a=b*ans
        return f"{a} ÷ {b}",ans

    # LEVEL 5
    a=random.randint(10,50)
    b=random.randint(5,20)
    c=random.randint(1,10)
    return f"{a} + {b} - {c}",a+b-c

def create_options(correct):
    options=[correct]
    while len(options)<4:
        fake=correct+random.randint(-10,10)
        if fake>=0 and fake not in options:
            options.append(fake)
    random.shuffle(options)
    return options

# MENU
def menu():
    while True:

        screen.fill((200,230,255))
        draw_animals()

        title=font_title.render("GAME MATEMATIKA ANAK",True,BLACK)
        screen.blit(title,(WIDTH/2-title.get_width()/2, HEIGHT*0.15))

        btn1=pygame.Rect(WIDTH*0.1, HEIGHT*0.35, WIDTH*0.8, HEIGHT*0.08)
        btn2=pygame.Rect(WIDTH*0.1, HEIGHT*0.48, WIDTH*0.8, HEIGHT*0.08)
        btn3=pygame.Rect(WIDTH*0.1, HEIGHT*0.61, WIDTH*0.8, HEIGHT*0.08)

        pygame.draw.rect(screen,GREEN,btn1,40)
        pygame.draw.rect(screen,BLUE,btn2,40)
        pygame.draw.rect(screen,PURPLE,btn3,40)

        t1=font_mid.render("1 PLAYER",True,WHITE)
        t2=font_mid.render("2 PLAYER",True,WHITE)
        t3=font_mid.render("MODE ANAK 5 TAHUN",True,WHITE)

        screen.blit(t1,(btn1.centerx-t1.get_width()/2,btn1.centery-20))
        screen.blit(t2,(btn2.centerx-t2.get_width()/2,btn2.centery-20))
        screen.blit(t3,(btn3.centerx-t3.get_width()/2,btn3.centery-20))

        credit=font_credit.render("Created by Junaid Adzan Isnam",True,BLACK)
        screen.blit(credit,(WIDTH/2-credit.get_width()/2, HEIGHT*0.93))

        for event in pygame.event.get():

            if event.type==pygame.MOUSEBUTTONDOWN:
                pos=pygame.mouse.get_pos()

                if btn1.collidepoint(pos):
                    game(False,False)

                if btn2.collidepoint(pos):
                    game(True,False)

                if btn3.collidepoint(pos):
                    game(False,True)

        pygame.display.update()
        clock.tick(60)

# GAME
def game(two_player,kid):

    score1=0
    score2=0
    benar1=0
    salah1=0
    benar2=0
    salah2=0

    player=1
    level=1
    question_count=0
    timer=10

    start_ticks=pygame.time.get_ticks()
    question,correct=generate_question(level,kid)
    options=create_options(correct)

    while True:

        seconds=(pygame.time.get_ticks()-start_ticks)/1000
        remain=max(0,timer-int(seconds))

        if remain==0:

            sound_wrong()
            create_star()
            show_feedback("AYO AQIRAH COBA LAGI",RED)

            if player==1:
                salah1+=1
            else:
                salah2+=1

            question_count+=1

            if question_count%10==0:
                level+=1
                if level>5: level=5

            if question_count>=50:
                result(score1,score2,benar1,salah1,benar2,salah2,two_player)
                return

            question,correct=generate_question(level,kid)
            options=create_options(correct)
            start_ticks=pygame.time.get_ticks()

        screen.fill((220,240,255))
        draw_animals()
        draw_stars()
        draw_feedback()

        lvl=font_small.render(f"LEVEL {level}",True,BLACK)
        screen.blit(lvl,(20,20))

        soal=font_big.render(question,True,BLACK)
        screen.blit(soal,(WIDTH/2-soal.get_width()/2, HEIGHT*0.25))

        buttons=[]
        y=int(HEIGHT*0.45)

        for opt in options:

            rect=pygame.Rect(WIDTH*0.1,y,WIDTH*0.8,HEIGHT*0.075)

            shadow=rect.copy()
            shadow.y+=6
            pygame.draw.rect(screen,(180,200,220),shadow,border_radius=40)

            pygame.draw.rect(screen,BLUE,rect,border_radius=40)

            txt=font_mid.render(str(opt),True,WHITE)
            screen.blit(txt,(rect.centerx-txt.get_width()/2,
                             rect.centery-txt.get_height()/2))

            buttons.append((rect,opt))
            y+=HEIGHT*0.11

        for event in pygame.event.get():

            if event.type==pygame.MOUSEBUTTONDOWN:

                for rect,val in buttons:

                    if rect.collidepoint(event.pos):

                        question_count+=1

                        if val==correct:
                            sound_correct()
                            create_star()
                            show_feedback("YEHH AQIRAH BERHASIL!",GREEN)

                            if player==1:
                                score1+=10; benar1+=1
                            else:
                                score2+=10; benar2+=1
                        else:
                            sound_wrong()
                            show_feedback("AYO AQIRAH COBA LAGI",RED)

                            if player==1:
                                salah1+=1
                            else:
                                salah2+=1

                        if two_player:
                            player=2 if player==1 else 1

                        if question_count%10==0:
                            level+=1
                            if level>5: level=5

                        if question_count>=50:
                            result(score1,score2,benar1,salah1,benar2,salah2,two_player)
                            return

                        question,correct=generate_question(level,kid)
                        options=create_options(correct)
                        start_ticks=pygame.time.get_ticks()

        pygame.display.update()
        clock.tick(60)

# RESULT
def result(s1,s2,b1,sl1,b2,sl2,two):

    while True:

        screen.fill((255,240,200))

        title=font_big.render("SELESAI",True,BLACK)
        screen.blit(title,(WIDTH/2-title.get_width()/2, HEIGHT*0.3))

        if two:

            t1=font_mid.render(f"P1 Skor : {s1}",True,GREEN)
            t2=font_small.render(f"Benar {b1}  Salah {sl1}",True,BLACK)

            t3=font_mid.render(f"P2 Skor : {s2}",True,BLUE)
            t4=font_small.render(f"Benar {b2}  Salah {sl2}",True,BLACK)

            screen.blit(t1,(WIDTH/2-t1.get_width()/2, HEIGHT*0.45))
            screen.blit(t2,(WIDTH/2-t2.get_width()/2, HEIGHT*0.50))
            screen.blit(t3,(WIDTH/2-t3.get_width()/2, HEIGHT*0.60))
            screen.blit(t4,(WIDTH/2-t4.get_width()/2, HEIGHT*0.65))

        else:

            t1=font_mid.render(f"Skor : {s1}",True,GREEN)
            t2=font_mid.render(f"Benar : {b1}",True,BLUE)
            t3=font_mid.render(f"Salah : {sl1}",True,RED)

            screen.blit(t1,(WIDTH/2-t1.get_width()/2, HEIGHT*0.48))
            screen.blit(t2,(WIDTH/2-t2.get_width()/2, HEIGHT*0.58))
            screen.blit(t3,(WIDTH/2-t3.get_width()/2, HEIGHT*0.68))

        pygame.display.update()
        clock.tick(60)

menu()