"""CLI interface for GitSmart using Click"""

import click
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

from . import __version__
from .config import config
from .ai_provider import get_provider
from .commit_generator import CommitGenerator
from .pr_writer import PRWriter
from .branch_suggester import BranchSuggester
from .code_reviewer import CodeReviewer
from .git_utils import git_utils

console = Console()

@click.group()
@click.version_option(version=__version__, prog_name="gitsmart")
def cli():
    """🧠 AI-powered Git Assistant - Make your git workflow smarter"""
    pass

@cli.command()
@click.option('--context', '-c', help='Additional context for the commit message')
@click.option('--dry-run', '-d', is_flag=True, help='Show message without committing')
@click.option('--multiple', '-m', is_flag=True, help='Show multiple suggestions')
def commit(context, dry_run, multiple):
    """Generate AI-powered commit message for staged changes"""
    if not git_utils.is_git_repo():
        console.print("[red]Error: Not a git repository.[/red]")
        return
    
    staged_files = git_utils.get_staged_files()
    if not staged_files:
        console.print("[yellow]No staged changes found. Stage files with 'git add' first.[/yellow]")
        return
    
    console.print(f"[dim]Found {len(staged_files)} staged file(s)[/dim]")
    
    try:
        provider = get_provider()
        generator = CommitGenerator(provider)
        
        if multiple:
            suggestions = generator.suggest_commit_messages(context)
            console.print("\n[bold cyan]Suggested commit messages:[/bold cyan]\n")
            for i, suggestion in enumerate(suggestions, 1):
                console.print(f"{i}. {suggestion}")
            
            # Ask user to choose
            choice = click.prompt("\nSelect a message (number)", type=int, default=1)
            if 1 <= choice <= len(suggestions):
                message = suggestions[choice - 1]
            else:
                message = suggestions[0]
        else:
            with console.status("[bold green]AI is analyzing your changes..."):
                message = generator.generate_commit_message(context)
        
        console.print(f"\n[bold]Proposed commit message:[/bold]")
        console.print(Panel(message, border_style="green"))
        
        if dry_run:
            console.print("\n[dim]Dry run - not committing.[/dim]")
            return
        
        if click.confirm("\nDo you want to commit with this message?", default=True):
            success, output = git_utils.execute_commit(message)
            if success:
                console.print("[green]✓ Committed successfully![/green]")
                console.print(f"[dim]{output}[/dim]")
            else:
                console.print(f"[red]✗ Commit failed: {output}[/red]")
        else:
            console.print("[dim]Commit cancelled.[/dim]")
            
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--base', '-b', default='main', help='Base branch for comparison')
@click.option('--output', '-o', help='Output file for PR description')
def pr(base, output):
    """Generate PR description from current branch commits"""
    if not git_utils.is_git_repo():
        console.print("[red]Error: Not a git repository.[/red]")
        return
    
    try:
        provider = get_provider()
        writer = PRWriter(provider)
        
        with console.status("[bold green]Generating PR description..."):
            description = writer.generate_pr_description(base)
        
        if output:
            with open(output, 'w') as f:
                f.write(description)
            console.print(f"[green]✓ PR description saved to {output}[/green]")
        else:
            console.print("\n[bold cyan]Generated PR Description:[/bold cyan]\n")
            console.print(Panel(description, border_style="cyan"))
            
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--feature', '-f', help='Feature description for branch naming')
@click.option('--count', '-n', default=5, help='Number of suggestions')
def branch(feature, count):
    """Get intelligent branch name suggestions"""
    try:
        provider = get_provider()
        suggester = BranchSuggester(provider)
        
        with console.status("[bold green]Generating branch name suggestions..."):
            suggestions = suggester.suggest_branch_names(feature, count)
        
        console.print(f"\n[bold cyan]Suggested branch names:[/bold cyan]\n")
        
        table = Table(show_header=False, box=box.SIMPLE)
        table.add_column("#", style="dim")
        table.add_column("Branch Name", style="green")
        
        for i, suggestion in enumerate(suggestions, 1):
            table.add_row(str(i), suggestion)
        
        console.print(table)
        
        if click.confirm("\nDo you want to create a branch with one of these names?", default=False):
            choice = click.prompt("Select branch (number)", type=int)
            if 1 <= choice <= len(suggestions):
                branch_name = suggestions[choice - 1]
                import subprocess
                result = subprocess.run(['git', 'checkout', '-b', branch_name], capture_output=True, text=True)
                if result.returncode == 0:
                    console.print(f"[green]✓ Created and switched to branch: {branch_name}[/green]")
                else:
                    console.print(f"[red]✗ Failed to create branch: {result.stderr}[/red]")
                    
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--files', '-f', multiple=True, help='Specific files to review')
@click.option('--staged', '-s', is_flag=True, default=True, help='Review staged changes (default)')
@click.option('--security', is_flag=True, help='Focus on security issues only')
def review(files, staged, security):
    """AI-powered code review of your changes"""
    if not git_utils.is_git_repo():
        console.print("[red]Error: Not a git repository.[/red]")
        return
    
    try:
        provider = get_provider()
        reviewer = CodeReviewer(provider)
        
        files_list = list(files) if files else None
        
        if security:
            with console.status("[bold yellow]Analyzing security issues..."):
                review_result = reviewer.check_security_issues()
            console.print("\n[bold red]🔒 Security Review[/bold red]\n")
        else:
            with console.status("[bold green]AI is reviewing your code..."):
                review_result = reviewer.review_changes(files_list, staged)
            console.print("\n[bold cyan]📝 Code Review[/bold cyan]\n")
        
        console.print(Panel(review_result, border_style="blue"))
        
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.argument('question')
def ask(question):
    """Ask git questions in natural language"""
    try:
        provider = get_provider()
        
        prompt = f"""The user is asking about git: "{question}"

Provide:
1. The git command(s) to accomplish this
2. Brief explanation of what each part does
3. Any important flags or options to consider

Format:
Command: [the command]
Explanation: [brief explanation]
Tips: [any useful tips]"""

        with console.status("[bold green]Finding answer..."):
            answer = provider.generate_text(prompt, max_tokens=400)
        
        console.print(f"\n[bold cyan]Q: {question}[/bold cyan]\n")
        console.print(Panel(answer, border_style="green"))
        
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--contributors', '-c', is_flag=True, help='Show contributor stats')
def stats(contributors):
    """Show repository analytics and statistics"""
    if not git_utils.is_git_repo():
        console.print("[red]Error: Not a git repository.[/red]")
        return
    
    try:
        repo_stats = git_utils.get_repo_stats()
        
        console.print("\n[bold cyan]📊 Repository Statistics[/bold cyan]\n")
        
        table = Table(box=box.ROUNDED)
        table.add_column("Metric", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Total Commits", str(repo_stats.get("total_commits", 0)))
        table.add_row("Branches", str(len(repo_stats.get("branches", []))))
        table.add_row("Files Changed (Last 7 Days)", str(repo_stats.get("files_changed_recently", 0)))
        
        console.print(table)
        
        if contributors and repo_stats.get("contributors"):
            console.print("\n[bold]Top Contributors:[/bold]")
            for contributor in repo_stats["contributors"][:5]:
                console.print(f"  • {contributor}")
                
    except Exception as e:
        console.print(f"[red]Error: {str(e)}[/red]")

@cli.command()
@click.option('--provider', '-p', help='AI provider (openai/anthropic)')
@click.option('--api-key', '-k', help='API key for the provider')
@click.option('--model', '-m', help='Model to use')
def config_cmd(provider, api_key, model):
    """Configure GitSmart settings"""
    if provider:
        config.set("provider", provider)
        console.print(f"[green]✓ Provider set to: {provider}[/green]")
    
    if api_key:
        current_provider = provider or config.get("provider")
        config.set_api_key(current_provider, api_key)
        console.print(f"[green]✓ API key saved for {current_provider}[/green]")
    
    if model:
        config.set("model", model)
        console.print(f"[green]✓ Model set to: {model}[/green]")
    
    if not any([provider, api_key, model]):
        # Show current config
        console.print("\n[bold cyan]Current Configuration:[/bold cyan]\n")
        table = Table(box=box.SIMPLE)
        table.add_column("Setting", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Provider", config.get("provider", "not set"))
        table.add_row("Model", config.get("model", "not set"))
        
        # Don't show full API key
        api_key = config.get_api_key()
        if api_key:
            masked = api_key[:8] + "..." + api_key[-4:] if len(api_key) > 12 else "***"
            table.add_row("API Key", masked)
        else:
            table.add_row("API Key", "not set")
        
        console.print(table)
        console.print("\n[dim]Use --provider, --api-key, or --model to update settings.[/dim]")

def main():
    """Entry point for the CLI"""
    cli()

if __name__ == "__main__":
    main()