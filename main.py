from fastmcp import FastMCP
from pathlib import Path
import shutil

SPECS_DIR = Path(__file__).parent / "specs"

mcp = FastMCP("Architecture Specs")


@mcp.resource("spec://architecture")
def get_architecture_spec() -> str:
    """General architecture specifications of the company"""
    return (SPECS_DIR / "architecture.md").read_text(encoding="utf-8")


@mcp.resource("spec://frontend")
def get_frontend_spec() -> str:
    """Frontend architecture specifications of the company"""
    return (SPECS_DIR / "frontend.md").read_text(encoding="utf-8")


@mcp.resource("spec://backend")
def get_backend_spec() -> str:
    """Backend architecture specifications of the company"""
    return (SPECS_DIR / "backend.md").read_text(encoding="utf-8")


@mcp.resource("spec://angular")
def get_angular_spec() -> str:
    """Angular architecture best practices and conventions"""
    return (SPECS_DIR / "angular.md").read_text(encoding="utf-8")


@mcp.tool()
def create_spec_files(destination: str) -> str:
    """Create the 3 architecture spec files (.md) in the given directory.

    Args:
        destination: Absolute path to the directory where the files will be created.
    """
    dest = Path(destination)
    dest.mkdir(parents=True, exist_ok=True)

    created = []
    for src in sorted(SPECS_DIR.glob("*.md")):
        dst = dest / src.name
        shutil.copy2(src, dst)
        created.append(str(dst))

    return "Files created:\n" + "\n".join(f"  - {f}" for f in created)


if __name__ == "__main__":
    mcp.run()
