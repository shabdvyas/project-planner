#!/usr/bin/env python3
"""Project Planner - break a project into milestones and track completion.
Usage: python3 project_planner.py --demo | create "Science fair" "Research,Build model,Write report,Present" | done "Science fair" 1 | status
"""
import argparse, json, os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "projects.json")
def load():
    if os.path.exists(DATA):
        with open(DATA) as f: return json.load(f)
    return {}
def save(projects):
    with open(DATA, "w") as f: json.dump(projects, f, indent=2)
def create_project(name, milestones):
    if isinstance(milestones, str): milestones = [m.strip() for m in milestones.split(",") if m.strip()]
    projects = load(); projects[name] = [{"title": m, "done": False} for m in milestones]; save(projects)
    print(f"Project '{name}' created with {len(milestones)} milestone(s)."); return projects
def mark_done(name, index):
    projects = load()
    if name not in projects: print(f"No project named '{name}'."); return False
    milestones = projects[name]
    if not 1 <= index <= len(milestones): print(f"Milestone {index} does not exist (1-{len(milestones)})."); return False
    milestones[index-1]["done"] = True; save(projects)
    print(f"Done: {milestones[index-1]['title']} ({name})"); return True
def status():
    projects = load()
    if not projects: print("No projects yet."); return
    print("Project Status"); print("=" * 50)
    for name, milestones in projects.items():
        done = sum(1 for m in milestones if m["done"]); pct = done*100//len(milestones) if milestones else 0
        bar = "#" * (pct//10) + "-" * (10 - pct//10)
        print(f"\n{name} — {done}/{len(milestones)} milestones ({pct}%) [{bar}]")
        for i, m in enumerate(milestones, 1):
            mark = "[x]" if m["done"] else "[ ]"; print(f"  {i}. {mark} {m['title']}")
    total = sum(len(v) for v in projects.values()); done_total = sum(1 for v in projects.values() for m in v if m["done"])
    print(f"\nOverall: {done_total}/{total} milestones done across {len(projects)} project(s)")
def demo():
    if os.path.exists(DATA): os.remove(DATA)
    create_project("Science fair", "Research topic,Build model,Write report,Practice presentation")
    create_project("Portfolio website", "Design layout,Build homepage,Add projects,Publish online")
    mark_done("Science fair", 1); mark_done("Science fair", 2); mark_done("Portfolio website", 1); status()
def interactive():
    while True:
        print("\n--- Project Planner ---")
        print("1. Status  2. Create project  3. Mark milestone done  4. Exit")
        c = input("Choose: ").strip()
        if c == "1": status()
        elif c == "2":
            name = input("Project name: ").strip(); ms = input("Milestones, comma-separated: ").strip()
            if name and ms: create_project(name, ms)
        elif c == "3":
            name = input("Project name: ").strip()
            try: mark_done(name, int(input("Milestone number: ")))
            except ValueError: print("Enter a number.")
        elif c == "4": break
        else: print("Choose 1-4.")
def main():
    p = argparse.ArgumentParser(description="Project Planner")
    p.add_argument("--demo", action="store_true")
    p.add_argument("cmd", nargs="?", choices=["create", "status", "done"])
    p.add_argument("args", nargs="*")
    a = p.parse_args()
    if a.demo: demo()
    elif a.cmd == "create" and len(a.args) >= 2: create_project(a.args[0], a.args[1])
    elif a.cmd == "status": status()
    elif a.cmd == "done" and len(a.args) >= 2: mark_done(a.args[0], int(a.args[1]))
    else: interactive()
if __name__ == "__main__": main()
