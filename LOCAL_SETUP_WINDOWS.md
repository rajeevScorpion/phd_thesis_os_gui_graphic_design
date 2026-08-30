# Local Setup on Windows with VS Code and Codex

## One-time setup

1. Extract this project to a stable location, recommended:

   `D:\PHD\phd_thesis_os_gui_graphic_design`

2. Move or copy your existing board to:

   `D:\PHD\phd_thesis_os_gui_graphic_design\04_assets\boards\phd_research_work.excalidraw`

   Also copy your valid accepted proposal PDF to:

   `D:\PHD\phd_thesis_os_gui_graphic_design\01_sources\accepted_proposal\accepted_proposal_os_gui_graphic_design.pdf`

3. Open Visual Studio Code and choose **File → Open Folder**, then select the project root—not only the `.excalidraw` file.

4. Install/enable the official Codex extension, sign in and open the Codex sidebar.

5. Initialise Git if this is not already a repository. In the VS Code terminal:

   ```powershell
   git init
   git add .
   git commit -m "chore: establish migrated PhD thesis workspace"
   ```

   If Git asks for identity configuration, configure your name/email before the commit or ask Codex to guide you.

6. Start with the prompt in `START_HERE_CODEX.md`.

## Daily workflow

1. Open the project folder in VS Code.
2. Review `00_project/current_project_state.md` and `git status`.
3. Give Codex one bounded research, writing or board task.
4. Review changed Markdown/diffs and the Excalidraw board.
5. Update project state and create a meaningful checkpoint commit.

## Board collaboration rule

Do not save the Excalidraw file simultaneously from two processes. Close/pause it while Codex writes, then reopen or reload it after Codex reports that validation and saving are complete.

## Recommended permission posture

Begin with workspace write access and approval for actions outside the repository or for live network access. Expand permissions only for a specific justified task.
