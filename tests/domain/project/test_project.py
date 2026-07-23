from openep.domain.project.project import Project


def test_project_creation():
    project = Project(name="Testprojekt")

    assert project.name == "Testprojekt"
    assert project.description == ""
    assert project.id is not None


def test_project_has_electrical_network():
    project = Project(name="Testprojekt")

    assert project.electrical_network is not None
    assert project.electrical_network.board_count == 0