"""
typestry.toml: what a slip in it is told, and the packages that come of one.
"""

import json
import tomllib

import pytest

from gen import package
from gen.contract import ContractError
from gen.documents import Document, settings

SAID = '''
repo = "crumb/contracts"
package = "crumbs"
about = "What the bakery's services say to each other."

[documents.orders]
readers = { kitchen = "go", books = "python" }
kept = false
why = "Asked and answered at once."
'''


def test_what_it_says():
    found = settings(SAID)
    assert (found.repo, found.package, found.about) == ("crumb/contracts", "crumbs", "What the bakery's services say to each other")
    assert found.documents == {"orders": Document({"kitchen": "go", "books": "python"}, kept=False, why="Asked and answered at once.")}


@pytest.mark.parametrize("old, new, says", [
    ('package = "crumbs"\n', "", "it has to say package"),
    ('"crumbs"', '"Crumb-s"', "package is 'Crumb-s', and not a name that Python and npm both take"),
    ('"crumb/contracts"', '"https://github.com/crumb/contracts"', "and not an owner and a name on GitHub"),
    ("services say", 'services \\"say\\"', "and not one line"),
    ("[documents.orders]", "[document.orders]", "it has document, which isn't one of repo, package, about, initialisms, documents"),
    ("[documents.orders]", "[documents.Orders]", "the document 'Orders' has to be called something in small letters"),
    ("kept = false\n", "", "orders has to say kept"),
    ("kept = false", 'kept = "no"', "orders has kept as 'no', and not as true or false"),
    ("kept = false", "kept = false\npined = false", "orders has pined, which isn't one of"),
    ('"Asked and answered at once."', '""', "orders has why as '', and not as text"),
    ('"go"', '"cobol"', "kitchen reads orders in cobol, which isn't one of go, typescript, python, rust"),
    ("[documents.orders]", "[documents.orders", "typestry.toml: "),
])
def test_a_slip_in_it_is_named(old, new, says):
    assert old in SAID
    with pytest.raises(ContractError) as caught:
        settings(SAID.replace(old, new))
    assert says in str(caught.value)


def test_the_packages_are_the_registrys_own():
    files = package.files(settings(SAID))
    assert files.keys() == {"go/go.mod", "pyproject.toml", "setup.py", "python/crumbs/__init__.py", "python/crumbs/py.typed"}      # nobody reads TypeScript
    assert files["go/go.mod"].startswith("module github.com/crumb/contracts/go\n")
    project = tomllib.loads(files["pyproject.toml"])
    assert project["project"]["name"] == "crumbs" and project["tool"]["setuptools"]["packages"] == ["crumbs"]
    assert "from crumbs import a_document" in files["python/crumbs/__init__.py"]
    for name in ("setup.py", "python/crumbs/__init__.py"):
        compile(files[name], name, "exec")
    page = json.loads(package.files(settings(SAID.replace('"go"', '"typescript"')))["package.json"])
    assert (page["name"], page["repository"]) == ("crumbs", "github:crumb/contracts")
