import pygame
from random import randint

class Jahtaus:
    def __init__(self):
        pygame.init()

        self.leveys = 640
        self.korkeus = 480
        self.naytto = pygame.display.set_mode((self.leveys, self.korkeus + 30))
        self.fontti = pygame.font.SysFont('Calibri', 24)

        pygame.display.set_caption('Jahtauspeli')

        self.havio = False
        self.pisteet = 0

        self.lataa_kuvat()
        self.silmukka()

    def uusi_peli(self):
        self.__init__()

    # Ladataan ohjelman tarvitsemat tiedostot

    def lataa_kuvat(self):
        self.robo = pygame.image.load('robo.png')
        self.robo_x = 0
        self.robo_y = (self.korkeus - self.robo.get_height()) / 2

        self.hirvio = pygame.image.load('hirvio.png')
        self.hirvio_x = (self.leveys - self.hirvio.get_width())
        self.hirvio_y = (self.korkeus - self.hirvio.get_height()) / 2
        self.hirvion_nopeus = 5

        self.kolikko = pygame.image.load('kolikko.png')
        self.kolikko_x = randint(0, (self.leveys - self.kolikko.get_width()))
        self.kolikko_y = randint(0, (self.korkeus - self.kolikko.get_height()))

    def silmukka(self):
        while True:
            self.tutki_tapahtumat()
            self.piirra_naytto()
            self.onko_osuma()
            self.keraa_kolikko()

    # Luetaan pelaajan napinpainallukset, liikkuminen joko nuolilla tai wasd

    def tutki_tapahtumat(self):
        for t in pygame.event.get():
            if t.type == pygame.KEYDOWN:
                if t.key == pygame.K_LEFT or t.key == pygame.K_a:
                    self.liiku('v')
                if t.key == pygame.K_RIGHT or t.key == pygame.K_d:
                    self.liiku('o')
                if t.key == pygame.K_UP or t.key == pygame.K_w:
                    self.liiku('y')
                if t.key == pygame.K_DOWN or t.key == pygame.K_s:
                    self.liiku('a')
                if t.key == pygame.K_ESCAPE:
                    exit()
                if t.key == pygame.K_F2:
                    self.uusi_peli()
            if t.type == pygame.QUIT:
                exit()

    # Liikutetaan roboa pelaajan määrittämään suuntaan ja jahdataan hirviöllä jokaista painallusta kohden

    def liiku(self, suunta: str):
        if self.havio:
            return
        if suunta == 'v':
            self.robo_x -= 30
            self.jahtaa()
        if suunta == 'o':
            self.robo_x += 30
            self.jahtaa()
        if suunta == 'y':
            self.robo_y -= 30
            self.jahtaa()
        if suunta == 'a':
            self.robo_y += 30
            self.jahtaa()

    # Hirviön koordinaatit muuttuvat robon koordinaattien mukaan nopeuden verran

    def jahtaa(self):
        if self.robo_x <= self.hirvio_x:
            self.hirvio_x -= self.hirvion_nopeus
        if self.robo_y <= self.hirvio_y:
            self.hirvio_y -= self.hirvion_nopeus
        if self.robo_x >= self.hirvio_x:
            self.hirvio_x += self.hirvion_nopeus
        if self.robo_y >= self.hirvio_y:
            self.hirvio_y += self.hirvion_nopeus

    # Luodaan robolle ja hirviölle hitboxit ja tarkastetaan osuvatko ne

    def onko_osuma(self):
        robo_hitbox = self.robo.get_rect(topleft=(int(self.robo_x), int(self.robo_y)))
        hirvio_hitbox = self.hirvio.get_rect(topleft=(int(self.hirvio_x), int(self.hirvio_y)))
        if robo_hitbox.colliderect(hirvio_hitbox):
            self.havio = True

    # Luodaan robolle ja kolikolle hitboxit ja tarkastetaan osuvatko ne
    # Jos robo osuu kolikkoon, pisteet kasvavat yhdellä ja piirretään uusi kolikko

    def keraa_kolikko(self):
        robo_hitbox = self.robo.get_rect(topleft=(int(self.robo_x), int(self.robo_y)))
        kolikko_hitbox = self.kolikko.get_rect(topleft=(int(self.kolikko_x), int(self.kolikko_y)))
        if robo_hitbox.colliderect(kolikko_hitbox):
            self.lisaa_kolikko()
            self.hirvion_nopeus += 1
            self.pisteet += 1

    # Estetään pelaajan liike ruudun ulkopuolelle

    def rajat(self):
        self.robo_x = max(0, self.robo_x)
        self.robo_x = min(self.robo_x, (self.leveys - self.robo.get_width()))
        self.robo_y = max(0, self.robo_y)
        self.robo_y = min(self.robo_y, (self.korkeus - self.robo.get_height()))

    def lisaa_kolikko(self):
        self.kolikko_x = randint(0, (self.leveys - self.kolikko.get_width()))
        self.kolikko_y = randint(0, (self.korkeus - self.kolikko.get_height()))
        self.naytto.blit(self.kolikko, (self.kolikko_x, self.kolikko_y))

    def piirra_naytto(self):
        self.naytto.fill((50, 50, 50))

        self.rajat()
        self.piirra_teksti()
        self.naytto.blit(self.robo, (self.robo_x, self.robo_y))
        self.naytto.blit(self.hirvio, (self.hirvio_x, self.hirvio_y))
        self.naytto.blit(self.kolikko, (self.kolikko_x, self.kolikko_y))
        pygame.display.flip()

    def piirra_teksti(self):
        teksti = self.fontti.render(f'Pisteet: {self.pisteet}', True, (255, 255, 255))
        self.naytto.blit(teksti, (25, self.korkeus))

        ohjeet1 = self.fontti.render(f'F2 = Uusi peli', True, (255, 255, 255))
        self.naytto.blit(ohjeet1, ((self.leveys - 25 - ohjeet1.get_width()), self.korkeus))

        ohjeet2 = self.fontti.render('ESC = Lopeta', True, (255, 255, 255))
        self.naytto.blit(ohjeet2, ((self.leveys - ohjeet2.get_width()) / 2, self.korkeus))

        if self.havio:
            havioteksti = self.fontti.render('Hirviö sai sinut kiinni!', True, (255, 255, 255))
            x = (self.leveys - havioteksti.get_width()) / 2
            y = (self.korkeus - havioteksti.get_height()) / 2
            self.naytto.blit(havioteksti, (x, y))

if __name__ == '__main__':
    Jahtaus()