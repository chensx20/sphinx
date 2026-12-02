"""
    test_ext_autodoc_autoproperty
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Test the autodoc extension.  This tests mainly the Documenters; the auto
    directives are tested in a test source file translated by test_build.

    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import pytest

from .test_ext_autodoc import do_autodoc


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_properties(app):
    actual = do_autodoc(app, 'property', 'target.properties.Foo.prop')
    assert list(actual) == [
        '',
        '.. py:property:: Foo.prop',
        '   :module: target.properties',
        '   :type: int',
        '',
        '   docstring',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_class_properties(app):
    actual = do_autodoc(app, 'property', 'target.properties.ClassFoo.classprop')
    assert list(actual) == [
        '',
        '.. py:property:: ClassFoo.classprop',
        '   :module: target.properties',
        '   :classmethod:',
        '   :type: str',
        '',
        '   class property docstring',
        '',
    ]

    actual = do_autodoc(app, 'property', 'target.properties.AbstractFoo.classprop')
    assert list(actual) == [
        '',
        '.. py:property:: AbstractFoo.classprop',
        '   :module: target.properties',
        '   :abstractmethod:',
        '   :classmethod:',
        '   :type: str',
        '',
        '   abstract class property docstring',
        '',
    ]

    actual = do_autodoc(app, 'class', 'target.properties.ClassFoo', {'members': None})
    assert sum(line == '   .. py:property:: ClassFoo.classprop' for line in actual) == 1
