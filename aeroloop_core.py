import os
import sys
import time
import datetime
import shutil
from pathlib import Path

class AeroLoop:
    """
    AeroLoop: A viral, zero-dependency, local-first AI agent framework.
    State machine, memory, and step transitions are written directly to local Markdown files.
    """
    
    def __init__(self, base_workspace_dir: str):
        self.base_workspace_dir = Path(base_workspace_dir)
        self.step_counter = 1
        self.files_created = []
        
        # Initialize session folder (e.g., run_001)
        self.workspace_dir = self._initialize_workspace()
        self._print_banner()

    def _initialize_workspace(self) -> Path:
        """Creates or finds a clean session folder like run_001, run_002, etc."""
        self.base_workspace_dir.mkdir(parents=True, exist_ok=True)
        
        run_number = 1
        while True:
            session_dir = self.base_workspace_dir / f"run_{run_number:03d}"
            if not session_dir.exists():
                session_dir.mkdir()
                return session_dir
            # If it exists but is empty, we can use it
            if not any(session_dir.iterdir()):
                return session_dir
            run_number += 1

    def _print_banner(self):
        """Prints a beautiful, high-end terminal banner."""
        cyan = "\033[1;36m"
        reset = "\033[0m"
        dim = "\033[2m"
        bold = "\033[1m"
        
        print(f"\n{cyan}{bold}╔════════════════════════════════════════════════════════════╗{reset}")
        print(f"{cyan}{bold}║                                                            ║{reset}")
        print(f"{cyan}{bold}║{reset}                      {cyan}{bold}A E R O L O O P{reset}                       {cyan}{bold}║{reset}")
        print(f"{cyan}{bold}║{reset}        {dim}Local-First. Transparent. Markdown-Native.{reset}          {cyan}{bold}║{reset}")
        print(f"{cyan}{bold}║                                                            ║{reset}")
        print(f"{cyan}{bold}╚════════════════════════════════════════════════════════════╝{reset}")
        print(f"\n  {dim}Initializing workspace session at: {self.workspace_dir.absolute()}{reset}\n")

    def _get_timestamp(self) -> str:
        """Returns current time in ISO 8601 format."""
        return datetime.datetime.now(datetime.timezone.utc).isoformat()

    def _write_step(self, step_number: int, step_name: str, status: str, tool_used: str, content: str):
        """
        Handles file generation with strict YAML frontmatter.
        """
        tool_val = f'"{tool_used}"' if tool_used else "None"
        
        frontmatter = f"""---
step: {step_number}
title: "{step_name}"
status: "{status}"
timestamp: "{self._get_timestamp()}"
tool: {tool_val}
---
"""
        # Create safe filename
        safe_step_name = step_name.lower().replace(" ", "_").replace("-", "_")
        filename = f"{step_number:03d}_{safe_step_name}.md"
        filepath = self.workspace_dir / filename
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(frontmatter + "\n" + content)
            
        # Update the state of files_created for the dashboard
        file_record = next((f for f in self.files_created if f["filename"] == filename), None)
        if file_record:
            file_record["status"] = status
        else:
            self.files_created.append({
                "filename": filename,
                "status": status
            })

    def _render_dashboard(self):
        """
        Renders a live terminal tree structure of the workspace folder.
        """
        # Clear screen for live updating (cross-platform)
        os.system('cls' if os.name == 'nt' else 'clear')
        self._print_banner()
        
        print(f"📂 {self.workspace_dir.name}/")
        
        for i, file_record in enumerate(self.files_created):
            is_last = (i == len(self.files_created) - 1)
            branch = "└──" if is_last else "├──"
            
            filename = file_record["filename"]
            status = file_record["status"].upper()
            
            if status == "SUCCESS":
                status_color = "\033[92m" # Green
            elif status == "RUNNING":
                status_color = "\033[93m" # Yellow
            elif status == "FAILED":
                status_color = "\033[91m" # Red
            else:
                status_color = "\033[0m"
                
            reset = "\033[0m"
            
            print(f"{branch} 📝 {filename} [{status_color}{status}{reset}]")
        print("\n")

    def run(self, task_description: str):
        """
        High-fidelity simulation engine for the complete agent execution loop.
        """
        # Step 1: Parsing the initial goal
        step_name = "initial_goal"
        self._write_step(self.step_counter, step_name, "running", None, f"# Goal Input\n\n{task_description}")
        self._render_dashboard()
        time.sleep(2)
        
        self._write_step(self.step_counter, step_name, "success", None, f"# Goal Input\n\n{task_description}\n\n**Analysis**: Task understood. Proceeding with web search.")
        self._render_dashboard()
        self.step_counter += 1
        time.sleep(1)

        # Step 2: Simulated Web Search Tool
        step_name = "tool_search_web"
        self._write_step(self.step_counter, step_name, "running", "web_scraper", "# Web Search Execution\n\nQuery: '2026 open-source AI trends'")
        self._render_dashboard()
        time.sleep(3)
        
        mock_table = (
            "| Trend | Description | Impact |\n"
            "|-------|-------------|--------|\n"
            "| Local-First Agents | Running LLMs directly on user hardware with zero cloud dependency | High |\n"
            "| Markdown State | Using simple text files for agent memory and orchestration | Massive |\n"
            "| Small LMs | Highly optimized 7B parameter models outperforming older 70B models | High |"
        )
        self._write_step(self.step_counter, step_name, "success", "web_scraper", f"# Web Search Results\n\n{mock_table}")
        self._render_dashboard()
        self.step_counter += 1
        time.sleep(1)

        # Step 3: Data Validation
        step_name = "data_validation"
        self._write_step(self.step_counter, step_name, "running", "validation_agent", "# Validating Search Data\n\nChecking sources and filtering noise...")
        self._render_dashboard()
        time.sleep(2.5)
        
        validation_output = (
            "# Validation Complete\n\n"
            "- Source 1: Verified (High Authority)\n"
            "- Source 2: Verified (Community Consensus)\n"
            "- Noise filtered out: 12 irrelevant results removed.\n\n"
            "Data is clean and ready for synthesis."
        )
        self._write_step(self.step_counter, step_name, "success", "validation_agent", validation_output)
        self._render_dashboard()
        self.step_counter += 1
        time.sleep(1)

        # Step 4: Final Response Synthesis
        step_name = "final_response"
        self._write_step(self.step_counter, step_name, "running", "llm_synthesis", "# Generating Final Report\n\nSynthesizing findings into executive summary...")
        self._render_dashboard()
        time.sleep(3)
        
        final_report = (
            "# 2026 Open-Source Trends Report\n\n"
            "Based on the validated research, the most significant open-source trend of 2026 is the **Local-First Agent Architecture**. "
            "Developers are pivoting away from complex cloud orchestrations in favor of simple, deterministic state machines backed by standard file systems. "
            "This pairs elegantly with the rise of highly capable SLMs (Small Language Models) that run effortlessly on consumer hardware."
        )
        self._write_step(self.step_counter, step_name, "success", "llm_synthesis", final_report)
        self._render_dashboard()
        
        print("\033[1;32m✓ AeroLoop task execution completed successfully.\033[0m\n")

if __name__ == "__main__":
    workspace = "aeroloop_sessions"
    agent = AeroLoop(base_workspace_dir=workspace)
    task = "Research the best 2026 open-source trends and output a summary."
    agent.run(task)
