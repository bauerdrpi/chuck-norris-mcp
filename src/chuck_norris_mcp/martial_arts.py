from __future__ import annotations

from .models import MartialArt

MARTIAL_ARTS: dict[str, MartialArt] = {
    "tang soo do": MartialArt(
        name="Tang Soo Do",
        origin="Korea",
        description="A Korean martial art incorporating fighting principles from subak, as well as northern Chinese martial arts. Emphasizes powerful kicks and fluid hand techniques.",
        chuck_belt_rank="1st degree black belt (trained under Shin Jae-chul in South Korea during military service)",
    ),
    "brazilian jiu-jitsu": MartialArt(
        name="Brazilian Jiu-Jitsu",
        origin="Brazil",
        description="A martial art focusing on grappling and ground fighting. Promotes the concept that a smaller, weaker person can defend against a bigger, stronger opponent using leverage and technique.",
        chuck_belt_rank="3rd degree black belt (under the Machado brothers)",
    ),
    "chun kuk do": MartialArt(
        name="Chun Kuk Do",
        origin="United States",
        description="A hybrid martial art founded by Chuck Norris himself. Combines elements of Tang Soo Do and other martial arts into a complete fighting system with an emphasis on personal development.",
        chuck_belt_rank="Founder and 10th degree grandmaster",
    ),
    "taekwondo": MartialArt(
        name="Taekwondo",
        origin="Korea",
        description="A Korean martial art characterized by its emphasis on head-height kicks, jumping and spinning kicks, and fast kicking techniques.",
        chuck_belt_rank="Black belt",
    ),
    "karate": MartialArt(
        name="Karate",
        origin="Japan (Okinawa)",
        description="A striking art using punching, kicking, knee strikes, elbow strikes, and open-hand techniques. Various styles include Shotokan, Goju-ryu, and Kyokushin.",
        chuck_belt_rank="Black belt",
    ),
    "judo": MartialArt(
        name="Judo",
        origin="Japan",
        description="A modern martial art that focuses on throws, joint locks, and pins. Created by Jigoro Kano in 1882, it became an Olympic sport in 1964.",
        chuck_belt_rank="Black belt",
    ),
    "kung fu": MartialArt(
        name="Kung Fu",
        origin="China",
        description="A broad term for Chinese martial arts. Encompasses hundreds of fighting styles developed over centuries, including Shaolin, Wing Chun, and Tai Chi.",
        chuck_belt_rank=None,
    ),
    "muay thai": MartialArt(
        name="Muay Thai",
        origin="Thailand",
        description="Known as 'The Art of Eight Limbs', Muay Thai uses fists, elbows, knees, and shins. It is the national sport of Thailand.",
        chuck_belt_rank=None,
    ),
    "krav maga": MartialArt(
        name="Krav Maga",
        origin="Israel",
        description="A military self-defense system developed for the Israel Defense Forces. Focuses on real-world situations and emphasizes neutralizing threats quickly.",
        chuck_belt_rank=None,
    ),
    "aikido": MartialArt(
        name="Aikido",
        origin="Japan",
        description="A martial art that focuses on redirecting an attacker's energy. Founded by Morihei Ueshiba, it emphasizes harmony and non-resistance.",
        chuck_belt_rank=None,
    ),
}


def get_info(name: str) -> MartialArt | None:
    return MARTIAL_ARTS.get(name.lower())


def list_all() -> list[MartialArt]:
    return list(MARTIAL_ARTS.values())


def get_chuck_arts() -> list[MartialArt]:
    return [art for art in MARTIAL_ARTS.values() if art.chuck_belt_rank is not None]
