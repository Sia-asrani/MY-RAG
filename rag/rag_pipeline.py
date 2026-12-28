from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

from vector_db.search_qdrant import retrieve_qdrant
from reranking.reranker import rerank
from rag.context_builder import build_context
from rag.prompt_builder import build_prompt
from rag.llm_client import generate_answer
from rag.confidence import should_reject
from rag.query_correction import correct_query


console = Console()


def show_results(title, results):
    table = Table(title=title, show_lines=True)
    table.add_column("#", justify="right", style="dim", width=3)
    table.add_column("Score", justify="right", style="cyan")
    table.add_column("Section", style="yellow")
    table.add_column("Subsection")

    for rank, (score, chunk) in enumerate(results[:5], start=1):
        section = chunk.get("section") or "—"
        subsection = chunk.get("subsection") or chunk.get("text", "Untitled chunk")
        subsection_id = chunk.get("subsection_id") or "—"
        table.add_row(
            str(rank),
            f"{score:.4f}",
            escape(str(section)),
            f"{escape(str(subsection_id))} · {escape(str(subsection)[:72])}",
        )

    console.print(table)


def ask_handbook(query):
    console.print(Panel(
        escape(query),
        title="[bold cyan]Your question[/bold cyan]",
        border_style="cyan",
    ))
    search_query = correct_query(query)
    if search_query != query:
        console.print(f"[dim]Searching as:[/dim] [italic]{escape(search_query)}[/italic]")

    retrieved = retrieve_qdrant(search_query, top_k=10)

    if not retrieved:
        return "I could not find that information in the handbook."

    show_results("Retrieved candidates", retrieved)

    reranked = rerank(search_query, retrieved)
    show_results("After reranking", reranked)

    if should_reject(reranked):

        return (
            "I could not find that information "
            "in the handbook."
        )

    context = build_context(
        reranked,
        top_k=3
    )

    prompt = build_prompt(
        query,
        context
    )

    answer = generate_answer(
        prompt
    )

    return answer


if __name__ == "__main__":
    console.print(Panel(
        "Ask questions about the MUJ Academic Handbook.\n[dim]Type q to quit.[/dim]",
        title="[bold cyan]MUJ Handbook Assistant[/bold cyan]",
        border_style="cyan",
    ))
    while True:
        query = Prompt.ask("[bold cyan]Ask a question[/bold cyan]")
        if query.strip().lower() == "q":
            break

        answer = ask_handbook(query)
        console.print(Panel(
            escape(answer),
            title="[bold green]Handbook answer[/bold green]",
            border_style="green",
        ))
