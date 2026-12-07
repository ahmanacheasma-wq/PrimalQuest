from abc import ABC, abstractmethod


class PlayerEffect(ABC):
    """Decorator : interface commune pour le joueur et ses bonus."""

    @abstractmethod
    def speed_multiplier(self):
        ...

    @abstractmethod
    def damage_multiplier(self):
        ...


class BasePlayerEffect(PlayerEffect):
    """Composant de base : le joueur sans aucun bonus."""

    def speed_multiplier(self):
        return 1.0

    def damage_multiplier(self):
        return 1.0


class EffectDecorator(PlayerEffect):
    """Décorateur de base : enveloppe un autre effet et le laisse passer."""

    def __init__(self, inner):
        self.inner = inner

    def speed_multiplier(self):
        return self.inner.speed_multiplier()

    def damage_multiplier(self):
        return self.inner.damage_multiplier()


class SpeedBoostDecorator(EffectDecorator):
    """Bonus de vitesse : le joueur bouge plus vite."""

    FACTOR = 1.6

    def speed_multiplier(self):
        return self.inner.speed_multiplier() * self.FACTOR


class PowerBoostDecorator(EffectDecorator):
    """Bonus de puissance : les balles font plus de dégâts."""

    FACTOR = 2.0

    def damage_multiplier(self):
        return self.inner.damage_multiplier() * self.FACTOR


class ActiveBonus:
    """Un bonus temporaire : son nom, son décorateur et l'heure de fin."""

    def __init__(self, name, decorator_class, expires_at):
        self.name = name
        self.decorator_class = decorator_class
        self.expires_at = expires_at

    def is_expired(self, now):
        return now >= self.expires_at

    def seconds_left(self, now):
        return max(0, (self.expires_at - now + 999) // 1000)


def build_effect(active_bonuses):
    """Empile les décorateurs des bonus actifs sur l'effet de base."""

    effect = BasePlayerEffect()

    for bonus in active_bonuses:
        effect = bonus.decorator_class(effect)

    return effect