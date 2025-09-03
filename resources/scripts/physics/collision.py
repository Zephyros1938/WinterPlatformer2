from pyglm.glm import vec2, vec3
from resources.scripts.constants.const_math import INFINITY, NEG_INFINITY

def rotate()

class BoxCollider2D:
    def __init__(self, points: list[float], position: vec2, rotation: float):
        if points.__len__() % 2 == 1:
            raise ValueError(f"Points length must be a multiple of 2 for BoxCollider2D! Got {points.__len__()}!")
        elif points.__len__() < 8:
            raise Exception(f"Points length must be greater than or equal to 8 for BoxCollider2D! Got {points.__len__()}!")
        largestX = NEG_INFINITY
        largestY = NEG_INFINITY
        smallestX = INFINITY
        smallestY = INFINITY
        for i in range(points.__len__() // 2):
            x = points[i * 2]
            y = points[i * 2 + 1]
            if x > largestX: largestX = x
            if y > largestY: largestY = y
            if x < smallestX: smallestX = x
            if y < smallestY: smallestY = y
        self.center = vec2((largestX + smallestX) * 0.5, (largestY + smallestY) * 0.5)
        self.a = vec2(smallestX, smallestY)
        self.b = vec2(largestX, largestY)
        self.position = position
        self.rotation = rotation

    @property
    def minX(self)->float:
        return self.a.x
    @property
    def maxX(self)->float:
        return self.b.x
    @property
    def minY(self)->float:
        return self.a.y
    @property
    def maxY(self)->float:
        return self.b.y

    @classmethod
    def interset(a: Bo, b: cls):
        return a.minX <= b.maxX and
            a.maxX >= b.minX and
            a.minY <= b.maxY and
            a.maxY >= b.minY
