# Gridworld starter

A small Python grid-world project built during class. The code contains skeletons
to complete and a supplied Pygame preview that works from the start.

## Get started

Fork this repository for your group, then clone your fork:

```sh
git clone https://github.com/YOUR-GROUP/YOUR-REPO.git
cd YOUR-REPO
```

Use Python 3.12 and [uv](https://docs.astral.sh/uv/getting-started/installation/).
Install the dependencies and open the preview:

```sh
uv sync --locked
uv run python -m gridworld.views.pygame_render
```

The preview displays a fixed map. Close it with Escape or the window close
button. The playable game is not implemented yet; unfinished methods raise
`NotImplementedError`.

When opening a pull request, select your group's fork as the base repository.

## Repository tour

| Path | What you will find |
| --- | --- |
| [`gridworld/models/`](gridworld/models/) | Skeletons for tiles, the level and the player. |
| [`gridworld/engine.py`](gridworld/engine.py) | Skeleton for game rules and the game loop. |
| [`gridworld/controllers/`](gridworld/controllers/) | Keyboard input sources and the controller that translates keys into actions. |
| [`gridworld/views/`](gridworld/views/) | Terminal rendering skeleton and supplied Pygame view. |
| [`gridworld/contracts.py`](gridworld/contracts.py) | Shared data formats and interfaces between components. |
| [`gridworld/__main__.py`](gridworld/__main__.py) | Command-line entry point, with rendering and level arguments already declared. |
| [`levels/n0.json`](levels/n0.json) | The starting map: terrain, player start and exit coordinates. |
| [`initial_state.json`](initial_state.json) | Example of the game state passed to a view. |
| [`pyproject.toml`](pyproject.toml), [`uv.lock`](uv.lock), [`.python-version`](.python-version) | Dependencies and Python version used by the project. |

The engine applies game rules, the controller translates input, and the views
show the resulting state.

`PygameRender`, `PygameInput` and `BashRender.refresh` are supplied. The Pygame
sprites are embedded, so no separate asset download is needed.

## Verify a contribution

From the repository root, with Python 3.12 and uv:

```sh
uv sync --locked
uv run python -m pytest -q
```

The tests use controlled input/rendering and fake LLM replies. No running game
server, graphical window or Ollama service is required.
Before merging a PR, review its changes and check the latest revision's results.
A previous green run does not validate a later commit. S3-05 configures required
checks and an approving review in GitHub. Until activation, we follow this rule
manually; README text alone does not block merging.

After S3 integration, pushes and pull requests run the full test suite. A
successful push to main may produce a `gridworld-<SHA>` Actions artifact; PRs do
not deliver it. `REVISION.txt` identifies the checked commit. This is an archive,
not a release tag or deployment. See the delivery instructions below when added.

## Check the code with Ruff

Ruff reads the source without running it. It reports undefined names (`F821`),
unused imports (`F401`) and unused local variables (`F841`):

```sh
uv run ruff check gridworld tests
```

The GitHub workflow runs this command before pytest. Ruff finds mistakes in code
that no test executes; pytest checks the game rules.

## Contributors
Marie Portal
Eve 
Justin Tropis
Chloé Mañas
Oscar Schuler Ruiz
Mattis Pivetta
Marius Rorive


## Credits

Sprites: [Kenney Tiny Dungeon](https://kenney.nl/assets/tiny-dungeon), CC0.
