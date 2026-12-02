"""
    test_ext_autodoc_private_members
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Test the autodoc extension.  This tests mainly for private-members option.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import pytest

from test_ext_autodoc import do_autodoc


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_private_field(app):
    app.config.autoclass_content = 'class'
    options = {"members": None}
    actual = do_autodoc(app, 'module', 'target.private', options)
    assert list(actual) == [
        '',
        '.. py:module:: target.private',
        '',
        '',
        '.. py:function:: _public_function(name)',
        '   :module: target.private',
        '',
        '   public_function is a docstring().',
        '',
        '   :meta public:',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_private_field_and_private_members(app):
    app.config.autoclass_content = 'class'
    options = {"members": None,
               "private-members": None}
    actual = do_autodoc(app, 'module', 'target.private', options)
    assert list(actual) == [
        '',
        '.. py:module:: target.private',
        '',
        '',
        '.. py:function:: _public_function(name)',
        '   :module: target.private',
        '',
        '   public_function is a docstring().',
        '',
        '   :meta public:',
        '',
        '',
        '.. py:function:: private_function(name)',
        '   :module: target.private',
        '',
        '   private_function is a docstring().',
        '',
        '   :meta private:',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_selected_private_members(app):
    options = {"members": None, "private-members": "private_function"}
    actual = do_autodoc(app, 'module', 'target.private', options)
    assert '.. py:function:: private_function(name)' in actual
    assert '.. py:function:: _public_function(name)' in actual


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_selected_private_members_without_all_members(app):
    options = {"private-members": "private_function"}
    actual = do_autodoc(app, 'module', 'target.private', options)
    assert '.. py:function:: private_function(name)' in actual
    assert '.. py:function:: _public_function(name)' not in actual


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_selected_private_class_attribute(app):
    options = {"private-members": "_private_inst_attr"}
    actual = do_autodoc(app, 'class', 'target.Class', options)
    assert any('_private_inst_attr' in line for line in actual)


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_selected_private_member_in_members_and_private_members(app):
    options = {"members": "_private_inst_attr",
               "private-members": "_private_inst_attr"}
    actual = do_autodoc(app, 'class', 'target.Class', options)
    assert sum('_private_inst_attr' in line for line in actual) == 1, [
        line for line in actual if '_private_inst_attr' in line]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_selected_inherited_private_member_is_excluded_by_default(app):
    options = {"private-members": "_inherited_private"}
    actual = do_autodoc(app, 'class', 'target.inheritance.Derived', options)
    assert not any('_inherited_private' in line for line in actual)


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_selected_inherited_private_member_respects_superclass_exclusion(app):
    options = {"private-members": "_inherited_private", "inherited-members": "Base"}
    actual = do_autodoc(app, 'class', 'target.inheritance.Derived', options)
    assert not any('_inherited_private' in line for line in actual)


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_selected_private_special_member_requires_special_members(app):
    options = {"private-members": "__str__"}
    actual = do_autodoc(app, 'class', 'target.inheritance.SpecialMembers', options)
    assert not any('__str__' in line for line in actual)
