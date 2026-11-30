from app.coding.agent import ProjectDevelopmentAgent


_agent = ProjectDevelopmentAgent()


def develop_project(
    project_name: str,
    requirements: str,
):
    """Develop a complete project using Antigravity."""

    return _agent.develop(
        project_name=project_name,
        requirements=requirements,
    )
