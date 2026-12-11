# Project Planner

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

Break any project into milestones and track completion — from school assignments to a website launch.

## Features

- Create a project with a comma-separated milestone list
- Mark individual milestones done
- Per-project progress bar and percentage
- Overall progress across all projects
- Projects saved to `projects.json`

## How to Run

```bash
python3 project_planner.py --demo
python3 project_planner.py create "Science fair" "Research,Build model,Write report,Present"
python3 project_planner.py done "Science fair" 1
python3 project_planner.py status
python3 project_planner.py
```

## Example output

```
Project Status
==================================================

Science fair — 2/4 milestones (50%) [#####-----]
  1. [x] Research topic
  2. [x] Build model
  3. [ ] Write report
  4. [ ] Practice presentation

Portfolio website — 1/4 milestones (25%) [##--------]
  1. [x] Design layout
  2. [ ] Build homepage
  3. [ ] Add projects
  4. [ ] Publish online

Overall: 3/8 milestones done across 2 project(s)
```

## Author

Author: Shabd Vyas
