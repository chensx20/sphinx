class Base(object):
    def _inherited_private(self):
        """Inherited private function."""

    def inheritedmeth(self):
        """Inherited function."""

    @classmethod
    def inheritedclassmeth(cls):
        """Inherited class method."""

    @staticmethod
    def inheritedstaticmeth(cls):
        """Inherited static method."""


class Derived(Base):
    def inheritedmeth(self):
        # no docstring here
        pass


class SpecialMembers(object):
    def __str__(self):
        """String representation."""
        return 'SpecialMembers'
