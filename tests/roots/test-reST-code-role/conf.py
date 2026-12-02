from docutils import nodes
from docutils.parsers.rst import roles


def boundarycode_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    node = nodes.literal(rawtext, ' foo ', classes=['code'], language='python')
    return [node], []


roles.register_local_role('boundarycode', boundarycode_role)
