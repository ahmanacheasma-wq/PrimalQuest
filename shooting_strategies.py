import math
from abc import ABC, abstractmethod

from bullet import Bullet


class ShootingStrategy(ABC):
    """Strategy : une façon de tirer. Le modèle ne connaît que cette interface."""

    name = "Base"
    cooldown = 12  # nombre d'images entre deux tirs

    @abstractmethod
    def create_bullets(self, player, target_dx, target_dy, kind):
        """Renvoie la liste des balles à créer."""
        ...

    def _unit_vector(self, dx, dy):
        length = math.hypot(dx, dy)
        if not math.isfinite(length) or length == 0:
            return None
        return dx / length, dy / length

    def _make_bullet(self, player, ux, uy, kind):
        half_width = player.rect.width / 2
        half_height = player.rect.height / 2

        distance_x = half_width / abs(ux) if ux != 0 else float("inf")
        distance_y = half_height / abs(uy) if uy != 0 else float("inf")
        distance = min(distance_x, distance_y) + 8

        start_x = player.rect.centerx + ux * distance
        start_y = player.rect.centery + uy * distance

        if not math.isfinite(start_x) or not math.isfinite(start_y):
            return None

        return Bullet(start_x, start_y, kind=kind, direction=uy, dx=ux)


class SingleShot(ShootingStrategy):
    """Une seule balle vers la cible."""

    name = "Simple"
    cooldown = 12

    def create_bullets(self, player, target_dx, target_dy, kind):
        vector = self._unit_vector(target_dx, target_dy)
        if vector is None:
            return []

        bullet = self._make_bullet(player, vector[0], vector[1], kind)
        return [bullet] if bullet else []


class SpreadShot(ShootingStrategy):
    """Trois balles en éventail, autour de la cible."""

    name = "Eventail"
    cooldown = 20
    ANGLES = (-15, 0, 15)

    def create_bullets(self, player, target_dx, target_dy, kind):
        vector = self._unit_vector(target_dx, target_dy)
        if vector is None:
            return []

        ux, uy = vector
        bullets = []

        for angle in self.ANGLES:
            rad = math.radians(angle)
            vx = ux * math.cos(rad) - uy * math.sin(rad)
            vy = ux * math.sin(rad) + uy * math.cos(rad)

            bullet = self._make_bullet(player, vx, vy, kind)
            if bullet is not None:
                bullets.append(bullet)

        return bullets


class RapidShot(SingleShot):
    """Une balle, mais on peut tirer beaucoup plus souvent."""

    name = "Rapide"
    cooldown = 5