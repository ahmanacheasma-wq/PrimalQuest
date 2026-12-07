from observer import Observer


class SoundObserver(Observer):
    """Observer : joue un son quand un événement de tir arrive."""

    def __init__(self, shot_sound):
        self.shot_sound = shot_sound

    def update(self, event, data=None):
        if event == "shot_fired":
            self.shot_sound.play()