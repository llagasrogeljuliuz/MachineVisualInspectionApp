from PySide6.QtCore import QEasingCurve, QPropertyAnimation
from PySide6.QtWidgets import QGraphicsOpacityEffect, QPushButton


class AnimatedButton(QPushButton):

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.opacity_effect = QGraphicsOpacityEffect(self)
        self.opacity_effect.setOpacity(1.0)
        self.setGraphicsEffect(self.opacity_effect)

        self.opacity_animation = QPropertyAnimation(
            self.opacity_effect,
            b"opacity",
            self
        )
        self.opacity_animation.setDuration(140)
        self.opacity_animation.setEasingCurve(QEasingCurve.OutCubic)

        self.pressed.connect(self.animate_pressed)
        self.released.connect(self.animate_released)

    def enterEvent(self, event):

        super().enterEvent(event)
        self.animate_opacity(0.9)

    def leaveEvent(self, event):

        super().leaveEvent(event)
        self.animate_opacity(1.0)

    def animate_pressed(self):

        self.animate_opacity(0.72)

    def animate_released(self):

        self.animate_opacity(0.9 if self.underMouse() else 1.0)

    def animate_opacity(self, target):

        self.opacity_animation.stop()
        self.opacity_animation.setStartValue(
            self.opacity_effect.opacity()
        )
        self.opacity_animation.setEndValue(target)
        self.opacity_animation.start()
