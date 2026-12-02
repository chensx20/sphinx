from abc import abstractmethod


class Foo:
    """docstring"""

    @property
    def prop(self) -> int:
        """docstring"""


class ClassFoo:
    @classmethod
    @property
    def classprop(cls) -> str:
        """class property docstring"""


class AbstractFoo:
    @classmethod
    @property
    @abstractmethod
    def classprop(cls) -> str:
        """abstract class property docstring"""
