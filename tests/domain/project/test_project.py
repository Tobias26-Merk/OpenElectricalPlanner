from openep.domain.project.project import Project


def test_project_creation():
    project = Project(name="Testprojekt")

    assert project.name == "Testprojekt"
    assert project.description == ""
    assert project.id is not None